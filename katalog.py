from PIL import Image
import os
import numpy as np

# =========================
# KLASÖR AYARLARI
# =========================
INPUT = "urunler/ham"
OUTPUT = "600x800"

# =========================
# CANVAS AYARLARI
# =========================
CANVAS_W = 600
CANVAS_H = 800
TARGET_WIDTH = 420  # ana ürün genişliği

os.makedirs(OUTPUT, exist_ok=True)


def get_bbox(img):
    """
    Beyaza yakın olmayan alanları bulur.
    İnce üst-alt bantları ve gürültüyü elemek için
    satır/sütun yoğunluğu filtresi uygular.
    """
    arr = np.array(img.convert("RGB"))

    # Beyaza yakın olmayan pikseller
    mask = np.any(arr < 245, axis=2)

    # Satır ve sütun doluluğu
    row_counts = mask.sum(axis=1)
    col_counts = mask.sum(axis=0)

    # Çok ince yatay bantları temizle
    valid_rows = np.where(row_counts > mask.shape[1] * 0.10)[0]
    valid_cols = np.where(col_counts > mask.shape[0] * 0.02)[0]

    if len(valid_rows) == 0 or len(valid_cols) == 0:
        return None

    y_min, y_max = valid_rows.min(), valid_rows.max()
    x_min, x_max = valid_cols.min(), valid_cols.max()

    return (x_min, y_min, x_max, y_max)


for file in os.listdir(INPUT):
    if not file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        continue

    path = os.path.join(INPUT, file)

    try:
        img = Image.open(path).convert("RGB")

        # Ürün alanını bul
        bbox = get_bbox(img)
        product = img.crop(bbox) if bbox else img

        # Boyut bilgisi
        w, h = product.size

        # Sabit genişlik ile ölçekle
        scale = TARGET_WIDTH / w
        new_w = TARGET_WIDTH
        new_h = int(h * scale)

        product = product.resize((new_w, new_h), Image.LANCZOS)

        # 600x800 beyaz canvas
        canvas = Image.new("RGB", (CANVAS_W, CANVAS_H), (255, 255, 255))

        # Ortala
        x = (CANVAS_W - new_w) // 2
        y = (CANVAS_H - new_h) // 2

        canvas.paste(product, (x, y))

        # Kaydet
        save_path = os.path.join(OUTPUT, file)
        canvas.save(save_path, "JPEG", quality=95)

        print(f"✔ {file}")

    except Exception as e:
        print(f"❌ {file} hata: {e}")

print("\nBitti. Görseller 600x800 olarak hazırlandı.")