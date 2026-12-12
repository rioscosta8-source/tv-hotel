# Gera os QR codes da página. Troque os links abaixo e rode de novo.
import qrcode, qrcode.image.svg, pathlib
LINKS = {
    "wifi":      "WIFI:T:WPA;S:Hotel_Nacional;P:Nacional@1;;",
    "whatsapp":  "https://wa.me/5582981655407",            # REAL: recepção (82) 98165-5407
    "sugestoes": "https://example.com/sugestoes",           # EXEMPLO: caixinha de sugestões
    "avaliacao": "https://search.google.com/local/writereview?placeid=ChIJYXMQyJnVBQcRq8bmXOw8tl8",  # REAL (Manual da Marca)
}
pasta = pathlib.Path(__file__).parent / "qr"
for nome, dado in LINKS.items():
    q = qrcode.QRCode(border=1, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(dado); q.make(fit=True)
    q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(pasta / f"{nome}.svg")
print("QR gerados em", pasta)
