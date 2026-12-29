import cv2,numpy as np, json,csv
from pathlib import Path
# Native front 27 coordinates after 180-degree turn of cropped area. Rear in atlas coordinates.
marks=np.array([
[176,1096,571,2165],[174,1070,611,2165],[173,1044,654,2166],[369,1087,582,1874],[368,979,754,1871],[368,953,794,1871],
[130,858,941,2220],[104,944,808,2264],[292,705,1175,1974],[264,705,1173,2017],[234,706,1170,2061],[198,706,1168,2111],
[287,554,1398,1977],[325,571,1376,1923],[408,1285,257,1819],[192,1358,143,2156],[315,1351,150,1965],[346,1349,152,1918],
[870,1250,296,1085],[870,1220,350,1085],[1184,442,1592,624],[1307,893,880,391],[1404,893,886,217],[688,848,959,1384],
[975,1250,298,917],[1130,1087,558,645],[1330,652,1260,373],[1330,750,1094,370]],float)
def fit(p):return cv2.findHomography(p[:,:2],p[:,2:],0)[0]
def project(p,h):
 r=np.c_[p,np.ones(len(p))]@h.T
 return r[:,:2]/r[:,2:]
# Fit local logic field separately from the more oblique power components
p=marks[:18]
h=fit(p)
def loo(i):return np.linalg.norm(project(p[i:i+1,:2],fit(np.delete(p,i,0)))[0]-p[i,2:])
e=np.array([loo(i) for i in range(len(p))])
print("LOO median/max",np.median(e),max(e))
with open('research/registration.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['rear_atlas_x','rear_atlas_y','front_x','front_y','leave_one_out_error_px'])
 for pt,x in zip(p,e):w.writerow([*pt.astype(int),round(x,2)])
print(h)
a=np.array([[244,984],[290,603],[120,557],[434,741],[358,603],[314,815],[376,795],[467,562],[438,1063],[467,1061],[117,1128],[500,690]])
print(np.c_[a,project(a,h).round(1)])
Path('research/alignment.json').write_text(json.dumps(h.tolist()))

