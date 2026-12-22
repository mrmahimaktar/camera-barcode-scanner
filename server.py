from flask import Flask, request, jsonify, render_template
from pathlib import Path
from datetime import datetime, timedelta, timezone
import ipaddress, secrets, socket, threading
import pyautogui
from cryptography import x509
from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
BASE=Path(__file__).resolve().parent
CERT=BASE/'certs'; CERT.mkdir(exist_ok=True)
PIN=f'{secrets.randbelow(1000000):06d}'
app=Flask(__name__); app.config['MAX_CONTENT_LENGTH']=4096
lock=threading.Lock(); seen={}
def local_ip():
 s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
 try:
  s.connect(('10.255.255.255',1)); return s.getsockname()[0]
 except OSError: return '127.0.0.1'
 finally: s.close()
def certs(ip):
 ca_file=CERT/'camera-ca.cer'; ca_key=CERT/'ca-key.pem'
 now=datetime.now(timezone.utc)
 if not ca_file.exists() or not ca_key.exists():
  key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
  name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'Camera Barcode Local CA')])
  ca=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=3650)).add_extension(x509.BasicConstraints(ca=True,path_length=0),True).add_extension(x509.KeyUsage(digital_signature=True,content_commitment=False,key_encipherment=False,data_encipherment=False,key_agreement=False,key_cert_sign=True,crl_sign=True,encipher_only=False,decipher_only=False),True).add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()),False).sign(key,hashes.SHA256()))
  ca_file.write_bytes(ca.public_bytes(serialization.Encoding.DER)); ca_key.write_bytes(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
 ca=x509.load_der_x509_certificate(ca_file.read_bytes()); key=serialization.load_pem_private_key(ca_key.read_bytes(),password=None)
 sk=rsa.generate_private_key(public_exponent=65537,key_size=2048)
 names=[x509.IPAddress(ipaddress.ip_address(ip)),x509.IPAddress(ipaddress.ip_address('127.0.0.1')),x509.DNSName('localhost')]
 cert=(x509.CertificateBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,ip)])).issuer_name(ca.subject).public_key(sk.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=365)).add_extension(x509.SubjectAlternativeName(names),False).add_extension(x509.BasicConstraints(ca=False,path_length=None),True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),False).add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(key.public_key()),False).sign(key,hashes.SHA256()))
 cp=CERT/'server.pem'; kp=CERT/'server-key.pem'; cp.write_bytes(cert.public_bytes(serialization.Encoding.PEM)); kp.write_bytes(sk.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption())); return str(cp),str(kp)
@app.get('/')
def home(): return render_template('index.html')
@app.post('/api/scan')
def scan():
 d=request.get_json(silent=True)
 if not isinstance(d,dict) or not secrets.compare_digest(str(d.get('pin','')),PIN): return jsonify(ok=False,message='Wrong PIN'),403
 code=d.get('code'); ident=d.get('id')
 if not isinstance(code,str) or not code or len(code)>256 or not all(32<=ord(c)<=126 for c in code): return jsonify(ok=False,message='Only printable ASCII (max 256) supported'),400
 if not isinstance(ident,str) or not ident or len(ident)>100: return jsonify(ok=False,message='Invalid ID'),400
 try:
  with lock:
   if ident in seen: return jsonify(ok=True,duplicate=True)
   pyautogui.write(code,interval=0.001)
   if d.get('enter') is True: pyautogui.press('enter')
   seen[ident]=True
   if len(seen)>2000: seen.pop(next(iter(seen)))
  return jsonify(ok=True)
 except Exception as e:
  print(e); return jsonify(ok=False,message='PC input failed; check target before retrying'),500
if __name__=='__main__':
 ip=local_ip(); cert=certs(ip)
 print(f'\nPhone URL: https://{ip}:5443\nPairing PIN: {PIN}\nInstall certs\\camera-ca.cer as a CA certificate on Android first.\nKeep this window open. Ctrl+C to stop.\n',flush=True)
 app.run(host='0.0.0.0',port=5443,ssl_context=cert,debug=False,threaded=True)
