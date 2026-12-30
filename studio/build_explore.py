"""Build an offline prototype using only existing EIDOMA sample assets."""
import base64, io, json
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]
def img(rel, crop=None):
    p=R/rel
    with Image.open(p) as im:
        if crop:
            w,h=im.size
            a,b=crop
            im=im.crop((round(w*a/5),60,round(w*b/5),h))
        im.thumbnail((420,490))
        out=io.BytesIO()
        im.save(out,'WEBP',quality=82)
    return 'data:image/webp;base64,'+base64.b64encode(out.getvalue()).decode()
assets=[]
def add(id,kind,name,summary,tags,source='',preview='',state='仓库示例',**extra):
    assets.append(dict(id=id,kind=kind,name=name,summary=summary,tags=tags,source=source,preview=preview,state=state,**extra))
portrait='examples/core5-latest/C-portrait-labeled-contact.jpg'
for i,(name,cm,description,sheet) in enumerate([
    ('Masha',170,'圆脸与低侧丸子头','masha-four-view-v6.webp'),('Katrina',173,'短 bob 与双小马尾','katrina-four-view-v6.webp'),('Dasha',178,'锐利五官与高位丸子头','dasha-four-view-v6.webp'),('Vadim',175,'中亚面部特征与侧分发型','vadim-four-view-shorts-v7.webp'),('Liam',178,'东亚面部特征与黑色短发','liam-four-view-shorts-v9.webp')]):
    add(name.lower(),'角色',name,description+' · '+str(cm)+' cm',['角色一致性','肖像','四视图'],portrait,img(portrait,(i,i+1)),state='基准预览（裁自合图）',canon='examples/'+sheet)
for id,n,desc,tags in [
 ('suit-professional','都市职业','黑色修身职业套装',['职场','站姿','成熟']),
 ('dress','晚间裙装','紫黑色裙装',['礼服','站姿','优雅']),
 ('ethnic-robe','民族服饰','传统服饰研究参考',['民族','站姿','材质']),
 ('chinese-set','中式套装','红色中式服装示例',['传统','站姿','材质']),
 ('festival','冬季节日','红色节日搭配',['节日','站姿','冬季']),
 ('daily-casual','日常休闲','既有日常服装样例',['日常','站姿','轻松'])]:
    p='examples/outfits/'+id+'.webp'
    add(id,'服装',n,desc,tags,p,img(p),state='既有分类示例（非34套全档）')
for id,n,desc,tags,pose in [
 ('standing','自然站立','双脚落地，肩颈自然',['站姿','角色一致性','职场'],'stand'),
 ('seated','自然坐姿','座椅支撑，手脚完整',['坐姿','日常','轻松'],'sit'),
 ('walking','行走','前后脚交替，重心转移',['行走','日常','动作'],'walk'),
 ('gesture','抬手问候','手势清晰，与身体分离',['手势','日常','动作'],'wave')]:
    add(id,'姿势',n,desc,tags,state='原创骨架草案 · 非深度图',diagram=pose)
for id,n,p,desc in [
 ('closeup','A · 特写68','A-closeup68-labeled-contact.jpg','1000×1500，头高68%'),
 ('passport','B · 证件照','B-id-passport-labeled-contact.jpg','1050×1470，头高48%'),
 ('portrait','C · 标准肖像','C-portrait-labeled-contact.jpg','1408×1760，完整双肩'),
 ('fourview','D · 四视图','D-four-view-contact.jpg','FRONT / LEFT / BACK / RIGHT')]:
    # D may use base garment; link original rather than duplicate it as preview.
    path='examples/core5-latest/'+p
    add(id,'肖像',n,desc,['肖像','角色一致性','四视图'],path,img(path) if id!='fourview' else '',state='基准规格 · 合图索引')
for id,n,desc,tags in [
 ('desk','桌面工作','桌椅、电脑与咖啡杯',['职场','坐姿','日常']),
 ('street','城市漫步','人行空间与步行动线',['行走','日常','动作']),
 ('gallery','展览空间','站姿、完整场景道具与留白',['站姿','优雅','材质'])]:
    add(id,'场景',n,desc,tags,state='原创场景定义 · 待出图')
data=json.dumps(assets,ensure_ascii=False,separators=(',',':'))
template=(R/'studio/explore.template.html').read_text()
assert template.count('__CATALOG__')==1
(R/'studio/explore.html').write_text(template.replace('__CATALOG__',data))
print(f'{len(assets)} records; output {(R/"studio/explore.html").stat().st_size} bytes')
