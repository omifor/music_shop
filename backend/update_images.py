"""Update product image URLs to match instrument descriptions."""
import sys
sys.path.insert(0, '.')

from sqlalchemy import text
from database import engine

# product_id → Unsplash URL (фото реальных инструментов)
IMAGES = {
    # Электрогитары
    1: "https://images.unsplash.com/photo-1510915361869-fc0a2e4da0d8?w=500&q=80",   # Fender Stratocaster — красная электрогитара
    2: "https://images.unsplash.com/photo-1525201548942-d8732f6617a0?w=500&q=80",   # Gibson Les Paul — sunburst
    3: "https://images.unsplash.com/photo-1503431453-b0c2e4ee0c0e?w=500&q=80",      # Ibanez RG — тёмная шред-гитара
    4: "https://images.unsplash.com/photo-1556449895-a33c9dba33dd?w=500&q=80",      # PRS — двойной вырез

    # Акустические гитары
    5: "https://images.unsplash.com/photo-1510915228340-29c85a43dcfe?w=500&q=80",   # Yamaha FG800 — акустика
    6: "https://images.unsplash.com/photo-1556449895-a33c9dba33dd?w=500&q=80",      # Taylor 214ce — электроакустика
    7: "https://images.unsplash.com/photo-1516924962500-2b4b3b99ea02?w=500&q=80",   # Gibson J-45 — акустика тёплая

    # Бас-гитары
    8:  "https://images.unsplash.com/photo-1558098329-a11cff621064?w=500&q=80",      # Fender Jazz Bass
    9:  "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=500&q=80",   # Music Man StingRay — актив бас
    10: "https://images.unsplash.com/photo-1493676304819-0d7a8d026dcf?w=500&q=80",  # Ibanez SR500 — тонкий бас

    # Клавишные
    11: "https://images.unsplash.com/photo-1520523839897-38d4c927b6db?w=500&q=80",  # Roland FP-30X — цифровое пианино
    12: "https://images.unsplash.com/photo-1598488035139-bdbb2231ce04?w=500&q=80",  # Korg Minilogue — аналоговый синт
    13: "https://images.unsplash.com/photo-1571327073757-71d13458b09c?w=500&q=80",  # Nord Stage — сценическая клавиатура

    # Барабаны
    14: "https://images.unsplash.com/photo-1519892300165-cb5542fb47c7?w=500&q=80",  # Pearl Export — акустическая ударная установка
    15: "https://images.unsplash.com/photo-1571330735066-03aaa9429d89?w=500&q=80",  # Roland TD-17 — электронные барабаны
    16: "https://images.unsplash.com/photo-1524230516116-5c73a5abb3cf?w=500&q=80",  # Zildjian — тарелки

    # Аксессуары
    17: "https://images.unsplash.com/photo-1498038432153-d80f81ee56c4?w=500&q=80",  # Dunlop медиаторы — крупный план
    18: "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=500&q=80",  # D'Addario — струны
    19: "https://images.unsplash.com/photo-1598295893369-1918ffaf89a2?w=500&q=80",  # Boss TU-3 — педаль-тюнер
    20: "https://images.unsplash.com/photo-1507838153414-b4b713384a76?w=500&q=80",  # Gator — чехол для гитары
}

with engine.connect() as conn:
    for pid, url in IMAGES.items():
        conn.execute(
            text("UPDATE products SET image_url = :url WHERE id = :id"),
            {"url": url, "id": pid},
        )
    conn.commit()
    updated = conn.execute(text("SELECT COUNT(*) FROM products WHERE image_url IS NOT NULL")).scalar()
    print(f"Updated {updated} products with image URLs.")
