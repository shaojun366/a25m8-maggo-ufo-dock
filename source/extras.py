from build import *
# All accessory objects carry their own unique mesh, just like the main plate.
aux('A25M8_V6.2_Brace',[('16_Brace','12_Brace',162.5,160)])
i=names.index('16_Brace')
from checkspace import polygon,separate
for j in [1,2,3,7,8,9,10,13,14]:
 a,b=polygon('12_Brace',(151,51)),polygon(files[j],coords[j])
 assert max(separate(a,b),separate(b,a))>=5
build('A25M8_V6.2_10_Phone_Brace',[1,2,3,7,8,9,10,13,14,i],[coords[j] for j in [1,2,3,7,8,9,10,13,14]]+[(151,51)])
for k in ['T','R']:
 aux('Foot_'+k,[('Foot_'+k,'02_Foot_'+k,160,160)])
 aux('Knob_'+k,[('Knob_'+k,'05_Rear_'+k,160,160)])
aux('Knob_M',[('Knob_M','05_Rear_M',160,160)])
