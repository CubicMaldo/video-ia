import sys
from cuts import *
for n in ('point','shrug','shock','smug'): cut('b_'+n,Image.open(f'{S}/{n}_im.png'),K,sys.argv[3])
for n in ('neutral','deadpan','unimpressed','stressed','blank','shocked'): cut('b_'+n,Image.open(f'{S}/{n}_im.png'),.84,sys.argv[3])
