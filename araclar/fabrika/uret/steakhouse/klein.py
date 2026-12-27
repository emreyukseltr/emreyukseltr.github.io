# klein.py isler.json : [{"o":çıktı,"p":istem,"w":..,"h":..,"s":tohum,"g":[girdi resimleri]}] ; önce bütün istemler kodlanır, sonra çizim. Yerelde, ücretsiz (FLUX.2 klein 4B, Apache 2.0)
import sys,json,time,os,gc,torch
from PIL import Image
torch.set_grad_enabled(False);torch.set_num_threads(4)
from diffusers import Flux2KleinPipeline,Flux2Transformer2DModel,AutoencoderKLFlux2
D='/tmp/ey/mm/klein';J=json.load(open(sys.argv[1]));J=[j for j in J if not os.path.exists(j['o'])];A=int(sys.argv[2]) if len(sys.argv)>2 else 4
if not J:sys.exit('iş yok')
t=time.time();P=Flux2KleinPipeline.from_pretrained(D,transformer=None,vae=None,torch_dtype=torch.bfloat16)
E={}
for j in J:
    if j['p'] not in E:E[j['p']]=P.encode_prompt(prompt=j['p'],device='cpu',num_images_per_prompt=1,max_sequence_length=j.get('m',256))[0]
print('istemler',len(E),round(time.time()-t),'sn',flush=True);P.text_encoder=None;del P;gc.collect()
t=time.time();P=Flux2KleinPipeline.from_pretrained(D,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);P.set_progress_bar_config(disable=True);print('model',round(time.time()-t),'sn',flush=True)
for j in J:
    t=time.time();G=[Image.open(x).convert('RGB') for x in j.get('g',[])]
    im=P(image=G or None,prompt_embeds=E[j['p']],width=j['w'],height=j['h'],num_inference_steps=A,guidance_scale=1.0,generator=torch.Generator('cpu').manual_seed(j.get('s',1))).images[0]
    im.save(j['o']);print(j['o'],im.size,round(time.time()-t),'sn',flush=True)
