import socket,sys,json
def ask(path,*args):
 def pad(b):return b+b'\0'*(4-len(b)%4)
 import struct
 msg=pad(path.encode())+pad(b','+b''.join(b'i' if isinstance(x,int) else b's' for x in args))+b''.join(struct.pack('>i',x) if isinstance(x,int) else pad(x.encode()) for x in args)
 with socket.create_connection(('127.0.0.1',53000),2) as s:
  s.sendall(b'\xc0'+msg.replace(b'\xdb',b'\xdb\xdd').replace(b'\xc0',b'\xdb\xdc')+b'\xc0')
  if args or path.endswith(("/go","/previous","/next","/stop","/start")): return
  data=b''
  while b'\xc0' not in data:
   chunk=s.recv(65536)
   if not chunk:raise EOFError
   data=(data+chunk).lstrip(b'\xc0')
  raw=data.split(b'\xc0')[0].replace(b'\xdb\xdc',b'\xc0').replace(b'\xdb\xdd',b'\xdb')
  return json.loads(raw[raw.index(b'{'):].rstrip(b'\0'))
if __name__=='__main__':
 for p in sys.argv[1:]:
  try:print(str(ask(p))[:650])
  except Exception as e:print(e)
