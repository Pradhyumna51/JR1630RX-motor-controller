from pathlib import Path
from email.message import EmailMessage
from email import policy
from email.parser import BytesParser
import pymupdf as pdf
D=Path('documentation')
file=D/'JR1630RX_U1_request.pdf'
with pdf.open(file) as d:
 if file.stat().st_size>1500000:
  d.rewrite_images(dpi_threshold=440,dpi_target=300,quality=88)
  data=d.tobytes(garbage=4,deflate=True)
 else:data=file.read_bytes()
with pdf.open(stream=data,filetype='pdf') as d:
 assert len(d)==1 and '20170811' in d[0].get_text() and 'Flash' in d[0].get_text()
 assert not d[0].get_links()
 d[0].get_pixmap(matrix=pdf.Matrix(.86,.86)).save('research/extracted/packet.jpeg')
file.write_bytes(data)
m=EmailMessage(policy=policy.SMTP)
m['X-Unsent']='1'
m['To']='zcyhr@zcysmart.com'
m['Subject']='JR1630RX (20170811) 接收板 U1 型号及编程支持 / Receiver U1 inquiry'
m.set_content("""您好！

烦请转交负责早期景然童车控制器的工程师。附件为 JR1630RX 接收板照片，板上印有 20170811。请问贵司能否确认 U1 的完整型号、程序存储器类型，以及已出厂的芯片能否反复烧录用户自行编译的程序？如果支持，烦请提供官方工具、文档和恢复方法。如非贵司产品，能否告知应联系哪个部门或厂家？

谢谢！

Hello,

Could you please forward this to the engineering team for legacy Jingran ride-on vehicle controllers? The attached photos show the JR1630RX receiver marked 20170811. Can you confirm U1's full part number and program memory type, and whether the installed chip can be repeatedly programmed with owner-built firmware? If supported, please share the official tools, documentation and recovery process. If another team made this revision, a referral would be appreciated.

Thank you.""")
m.add_attachment(data,maintype='application',subtype='pdf',filename=file.name)
raw=m.as_bytes()
check=BytesParser(policy=policy.default).parsebytes(raw)
assert check['X-Unsent']=='1' and next(check.iter_attachments()).get_payload(decode=True)==data
(D/'JR1630RX_inquiry.eml').write_bytes(raw)
print(len(data),len(raw))
