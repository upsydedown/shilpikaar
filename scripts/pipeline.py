"""Run in a trusted project directory. Python 3.11+, optional opencv-python-headless."""
import argparse, json, hashlib, gzip, os, struct, statistics, subprocess, time, zipfile
from pathlib import Path

def save(p, obj):
    p.parent.mkdir(exist_ok=True, parents=True)
    tmp=p.with_suffix('.part')
    tmp.write_text(json.dumps(obj,indent=2))
    tmp.replace(p)

def photos():
    images=sorted(p for p in Path('photos').glob('*') if p.suffix.lower() in {'.jpg','.png','.jpeg','.webp'})
    if not images: return {'images':[], 'pairs':[]}
    import cv2 as cv
    import numpy as np
    cv.setRNGSeed(0)
    detector=cv.SIFT_create(nfeatures=2600)
    info=[]; data=[]; pairs=[]
    for p in images:
        gray=cv.imread(str(p),cv.IMREAD_GRAYSCALE)
        if gray is None: raise ValueError(str(p))
        scale=min(1,1800/max(gray.shape))
        sm=cv.resize(gray,None,fx=scale,fy=scale,interpolation=cv.INTER_AREA)
        kp,desc=detector.detectAndCompute(sm,None)
        data.append((np.array([k.pt for k in kp]),desc))
        info.append(dict(path=str(p),size=list(gray.shape[::-1]),scale=scale,features=len(kp),sharpness=cv.Laplacian(sm,cv.CV_64F).var(),median=float(np.median(gray))))
    bf=cv.BFMatcher()
    for i,(a,d) in enumerate(data):
        for j,(b,e) in enumerate(data[:i]):
            if min(len(a),len(b))<16:continue
            m=[x for x,y in bf.knnMatch(d,e,k=2) if x.distance<0.72*y.distance]
            if len(m)<16:continue
            u=np.float32([a[x.queryIdx] for x in m])
            v=np.float32([b[x.trainIdx] for x in m])
            F,mask=cv.findFundamentalMat(u,v,cv.FM_RANSAC,1.5,0.995)
            if F is None or mask is None:continue
            ok=mask.ravel().astype(bool)
            if ok.sum()<12:continue
            pairs.append(dict(indices=[i,j],count=int(ok.sum()),fraction=float(ok.mean()),points=np.hstack([u[ok]/info[i]['scale'],v[ok]/info[j]['scale']]).round(2).tolist()))
    return dict(images=info,pairs=pairs)

def inspect(p):
    blob=p.read_bytes()
    magic,ver,size,n,kind=struct.unpack_from('<4sIIII',blob)
    if (magic,ver,size,kind)!=(b'glTF',2,len(blob),0x4e4f534a): raise ValueError(p)
    doc=json.loads(blob[20:20+n])
    if any('uri' in x and not x['uri'].startswith('data:') for k in ['buffers','images'] for x in doc.get(k,[])):raise ValueError('External reference in '+str(p))
    tri=0
    for mesh in doc['meshes']:
        for prim in mesh['primitives']:
            if prim.get('mode',4)!=4:raise ValueError('Triangulate '+str(p))
            count=doc['accessors'][prim.get('indices',prim['attributes']['POSITION'])]['count']
            if count%3:raise ValueError(p)
            tri+=count//3
    if not tri:raise ValueError(p)
    return dict(bytes=size,triangles=tri,sha256=hashlib.sha256(blob).hexdigest())

def optimize(blob,history):
    key='gzip-v1-'+str(len(blob).bit_length())
    old=history.get(key,{}).get('level',6)
    trials={}
    def visit(levels):
        if not levels:return
        lev=levels[0]
        times=[]
        for _ in range(3):
            t=time.perf_counter()
            z=gzip.compress(blob,compresslevel=lev,mtime=0)
            times.append(time.perf_counter()-t)
            if gzip.decompress(z)!=blob:raise RuntimeError('Round trip failed')
        trials[lev]=dict(seconds=statistics.median(times),size=len(z))
        visit(levels[1:])
    visit(list(dict.fromkeys([old,1,3,6,9])))
    cap=min(v['size'] for v in trials.values())*1.01
    best=min((l for l in trials if trials[l]['size']<=cap),key=lambda l: trials[l]['seconds'])
    if trials[old]['size']<=cap and trials[best]['seconds']>=0.95*trials[old]['seconds']:best=old
    history[key]=dict(level=best,previous=old,trials=trials)
    return gzip.compress(blob,compresslevel=best,mtime=0)

def run():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['photos','build','pack'])
    parser.add_argument('--memory',type=Path,default=Path('.work/methods.json'))
    args=parser.parse_args()
    if args.mode!='pack':
        graph=photos()
        save(Path('.work/matches.json'),graph)
        print(len(graph['images']),'images,',len(graph['pairs']),'overlapping pairs')
        if args.mode=='photos':return
        stages=json.loads(Path('pipeline.json').read_text())
        for name in ['geometry','materials','bake','export','viewer','test']:
            argv=stages[name]
            if not isinstance(argv,list) or not argv:raise ValueError(name)
            subprocess.run(argv,check=True)
    out=Path('delivery')
    history=json.loads(args.memory.read_text()) if args.memory.exists() else {}
    models={name:inspect(out/name) for name in ['master.glb','mobile.glb','detail.glb']}
    if models['mobile.glb']['triangles']>models['detail.glb']['triangles'] or models['detail.glb']['triangles']>models['master.glb']['triangles']:raise ValueError('LOD order')
    for name in ['mobile.glb','detail.glb']:
        p=out/name
        p.with_suffix('.glb.gz').write_bytes(optimize(p.read_bytes(),history))
    save(out/'asset.json',dict(units='metres',models=models,preview='mobile.glb',detail='detail.glb'))
    with zipfile.ZipFile('delivery.part','w',zipfile.ZIP_DEFLATED,allowZip64=True) as z:
        for p in sorted(out.rglob('*')):
            if p.is_symlink() or p.name.startswith('.'):raise ValueError(str(p))
            if p.is_file():z.write(p,p.relative_to(out))
    with zipfile.ZipFile('delivery.part') as z:
        if z.testzip():raise ValueError('Archive corruption')
    os.replace('delivery.part','delivery.zip')
    save(args.memory,history)
    print(json.dumps(models))
if __name__=='__main__':run()
