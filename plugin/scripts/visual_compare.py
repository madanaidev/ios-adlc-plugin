#!/usr/bin/env python3
"""Measure matching-size screenshots without resizing or hiding differences."""
import argparse
import json
import tempfile
from pathlib import Path
from PIL import Image,ImageChops

def compare(reference,actual,channel_tolerance,max_mismatch_fraction,diff_path=None):
    if not type(channel_tolerance)==int or not 0<=channel_tolerance<=255:raise ValueError('Channel tolerance must be 0..255')
    if not type(max_mismatch_fraction) in (int,float) or not 0<=max_mismatch_fraction<=1:raise ValueError('Mismatch fraction must be 0..1')
    with Image.open(reference) as image:ref=image.convert('RGBA')
    with Image.open(actual) as image:current=image.convert('RGBA')
    if ref.size!=current.size:raise ValueError('Screenshot sizes differ; choose matching capture viewport')
    delta=ImageChops.difference(ref,current)
    raw=delta.tobytes();pixels=zip(raw[0::4],raw[1::4],raw[2::4],raw[3::4]);different=sum(max(pixel)>channel_tolerance for pixel in pixels)
    total=ref.width*ref.height;fraction=different/total
    if diff_path:
        target=Path(diff_path);target.parent.mkdir(parents=True,exist_ok=True)
        # Render opaque RGB differences so alpha=0 does not hide changed colors.
        r,g,b,a=delta.split();rgb=Image.merge('RGB',(ImageChops.lighter(r,a),ImageChops.lighter(g,a),ImageChops.lighter(b,a)))
        rgb.save(target,format='PNG')
    return {'dimensions':list(ref.size),'channelTolerance':channel_tolerance,'maxMismatchFraction':max_mismatch_fraction,'mismatchFraction':fraction,'changedPixels':different,'totalPixels':total,'status':'passed' if fraction<=max_mismatch_fraction else 'failed'}

def compare_scaled(reference,actual,channel_tolerance,max_mismatch_fraction,viewport_points,reference_scale,actual_scale,diff_path=None):
    """Explicit density normalization only; never crop or change logical viewport."""
    if not isinstance(viewport_points,(list,tuple)) or len(viewport_points)!=2 or any(type(v)!=int or v<=0 for v in viewport_points):
        raise ValueError('Positive integer viewport points required')
    if any(type(s)!=int or s not in (1,2,3) for s in (reference_scale,actual_scale)):
        raise ValueError('Explicit integer image scales 1, 2 or 3 required')
    images=[];dimensions=[]
    for path,scale in ((reference,reference_scale),(actual,actual_scale)):
        with Image.open(path) as image:
            if image.size!=tuple(v*scale for v in viewport_points):
                raise ValueError('Image dimensions do not match declared point viewport and scale')
            dimensions.append(list(image.size));images.append(image.convert('RGBA'))
    scale=min(reference_scale,actual_scale);size=tuple(v*scale for v in viewport_points)
    with tempfile.TemporaryDirectory() as folder:
        paths=[]
        for index,image in enumerate(images):
            path=Path(folder)/f'{index}.png'
            if image.size!=size:image=image.resize(size,Image.Resampling.LANCZOS)
            image.save(path);paths.append(path)
        result=compare(*paths,channel_tolerance,max_mismatch_fraction,diff_path)
    result.update(referenceDimensions=dimensions[0],actualDimensions=dimensions[1],
                  viewportPoints=list(viewport_points),referenceScale=reference_scale,actualScale=actual_scale,
                  normalization='uniform-density-lanczos',comparisonScale=scale)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--reference',required=True);p.add_argument('--actual',required=True);p.add_argument('--diff',required=True);p.add_argument('--channel-tolerance',type=int,required=True);p.add_argument('--max-mismatch-fraction',type=float,required=True)
    p.add_argument('--viewport-points',nargs=2,type=int);p.add_argument('--reference-scale',type=int);p.add_argument('--actual-scale',type=int)
    # Parse after declaring density options.
    a=p.parse_args()
    try:
        density=(a.viewport_points,a.reference_scale,a.actual_scale)
        if any(v is not None for v in density) and any(v is None for v in density):raise ValueError('All density options must be supplied together')
        r=compare_scaled(a.reference,a.actual,a.channel_tolerance,a.max_mismatch_fraction,*density,a.diff) if a.viewport_points else compare(a.reference,a.actual,a.channel_tolerance,a.max_mismatch_fraction,a.diff)
        print(json.dumps(r,indent=2));return 0 if r['status']=='passed' else 2
    except (ValueError,OSError) as e:p.exit(1,str(e)+'\n')
if __name__=='__main__':raise SystemExit(main())
