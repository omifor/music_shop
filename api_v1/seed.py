"""Seed script — populates categories and products."""
import sys
sys.path.insert(0, '.')

from database import engine
from model.base import Base
import model  # noqa: F401
from model.category import Category
from model.product import Product
from sqlalchemy.orm import Session

CATEGORIES = [
    {"name": "Электрогитары",       "slug": "electric-guitars"},
    {"name": "Акустические гитары", "slug": "acoustic-guitars"},
    {"name": "Бас-гитары",          "slug": "bass-guitars"},
    {"name": "Клавишные",           "slug": "keyboards"},
    {"name": "Барабаны и перкуссия","slug": "drums"},
    {"name": "Аксессуары",          "slug": "accessories"},
]

# Unsplash CDN — конкретные фото музыкальных инструментов
PRODUCTS = [
    # ── Электрогитары ────────────────────────────────────────────────
    {
        "category_slug": "electric-guitars",
        "name": "Fender Stratocaster Player",
        "price": 89990.0,
        "description": "Легендарная гитара с тремя звукоснимателями Single-Coil. Идеальна для блюза, рока и фанка.",
        "image_url": "https://images.unsplash.com/photo-1510915361869-fc0a2e4da0d8?w=500&q=80",
    },
    {
        "category_slug": "electric-guitars",
        "name": "Gibson Les Paul Standard",
        "price": 159990.0,
        "description": "Классика с хамбакерами. Насыщенный, тёплый звук — выбор рок-гитаристов по всему миру.",
        "image_url": "https://images.unsplash.com/photo-1525201548942-d8732f6617a0?w=500&q=80",
    },
    {
        "category_slug": "electric-guitars",
        "name": "Ibanez RG550",
        "price": 74990.0,
        "description": "Скоростная гитара для металла и хард-рока. Тонкий гриф и Floyd Rose тремоло.",
        "image_url": "https://images.unsplash.com/photo-1503431453-b0c2e4ee0c0e?w=500&q=80",
    },
    {
        "category_slug": "electric-guitars",
        "name": "PRS SE Custom 24",
        "price": 69990.0,
        "description": "Универсальная гитара с хамбакерами с coil-split. Отличная отделка и звук.",
        "image_url": "https://images.unsplash.com/photo-1556449895-a33c9dba33dd?w=500&q=80",
    },

    # ── Акустические гитары ──────────────────────────────────────────
    {
        "category_slug": "acoustic-guitars",
        "name": "Yamaha FG800",
        "price": 22990.0,
        "description": "Народный выбор начинающих и опытных музыкантов. Верхняя дека из ели, тёплый звук.",
        "image_url": "https://images.unsplash.com/photo-1510915228340-29c85a43dcfe?w=500&q=80",
    },
    {
        "category_slug": "acoustic-guitars",
        "name": "Taylor 214ce",
        "price": 119990.0,
        "description": "Электро-акустика с выраженными высокими частотами. Отличная проекция звука.",
        "image_url": "https://images.unsplash.com/photo-1556449895-a33c9dba33dd?w=500&q=80",
    },
    {
        "category_slug": "acoustic-guitars",
        "name": "Gibson J-45 Standard",
        "price": 189990.0,
        "description": "Самая популярная акустическая гитара Gibson. Тёплый, «деревянный» тон.",
        "image_url": "https://images.unsplash.com/photo-1516924962500-2b4b3b99ea02?w=500&q=80",
    },

    # ── Бас-гитары ───────────────────────────────────────────────────
    {
        "category_slug": "bass-guitars",
        "name": "Fender Jazz Bass",
        "price": 94990.0,
        "description": "Культовый инструмент с двумя однокатушечными звукоснимателями. Гибкий, читаемый звук.",
        "image_url": "https://images.unsplash.com/photo-1558098329-a11cff621064?w=500&q=80",
    },
    {
        "category_slug": "bass-guitars",
        "name": "Music Man StingRay",
        "price": 139990.0,
        "description": "Активная электроника, мощный хамбакер. Слэп-монстр с узнаваемым характером.",
        "image_url": "https://images.unsplash.com/photo-1485955900006-10f4d324d411?w=500&q=80",
    },
    {
        "category_slug": "bass-guitars",
        "name": "Ibanez SR500",
        "price": 59990.0,
        "description": "Тонкий и лёгкий корпус, активная электроника Bartolini. Идеален для джаза и фьюжна.",
        "image_url": "https://images.unsplash.com/photo-1493676304819-0d7a8d026dcf?w=500&q=80",
    },

    # ── Клавишные ────────────────────────────────────────────────────
    {
        "category_slug": "keyboards",
        "name": "Roland FP-30X",
        "price": 49990.0,
        "description": "Цифровое пианино с 88 взвешенными клавишами. Реалистичный рояльный звук и отклик.",
        "image_url": "https://images.unsplash.com/photo-1520523839897-38d4c927b6db?w=500&q=80",
    },
    {
        "category_slug": "keyboards",
        "name": "Korg Minilogue XD",
        "price": 69990.0,
        "description": "Аналоговый полифонический синтезатор 4 голоса + цифровой движок. Широкие возможности для саунд-дизайна.",
        "image_url": "https://images.unsplash.com/photo-1598488035139-bdbb2231ce04?w=500&q=80",
    },
    {
        "category_slug": "keyboards",
        "name": "Nord Stage 4",
        "price": 399990.0,
        "description": "Профессиональная сценическая клавиатура. Рояль, орган и синтезатор в одном корпусе.",
        "image_url": "https://images.unsplash.com/photo-1571327073757-71d13458b09c?w=500&q=80",
    },

    # ── Барабаны ─────────────────────────────────────────────────────
    {
        "category_slug": "drums",
        "name": "Pearl Export EXX",
        "price": 54990.0,
        "description": "Полная установка 5-и частей: 22\"-бас, том 10\", 12\", 16\", малый 14\". Отличный старт.",
        "image_url": "https://images.unsplash.com/photo-1519892300165-cb5542fb47c7?w=500&q=80",
    },
    {
        "category_slug": "drums",
        "name": "Roland TD-17KVX",
        "price": 129990.0,
        "description": "Электронная установка с меш-сеткой. Тихая игра дома с профессиональным звуком.",
        "image_url": "https://images.unsplash.com/photo-1571330735066-03aaa9429d89?w=500&q=80",
    },
    {
        "category_slug": "drums",
        "name": "Zildjian A Custom Cymbal Pack",
        "price": 39990.0,
        "description": "Набор тарелок: хай-хэт 14\", крэш 16\", райд 20\". Яркий звук для рок и поп сцены.",
        "image_url": "https://images.unsplash.com/photo-1524230516116-5c73a5abb3cf?w=500&q=80",
    },

    # ── Аксессуары ───────────────────────────────────────────────────
    {
        "category_slug": "accessories",
        "name": "Dunlop Tortex медиаторы (12 шт.)",
        "price": 490.0,
        "description": "Набор медиаторов 0.73mm. Стандарт для гитаристов по всему миру.",
        "image_url": "https://images.unsplash.com/photo-1498038432153-d80f81ee56c4?w=500&q=80",
    },
    {
        "category_slug": "accessories",
        "name": "D'Addario EXL110 струны",
        "price": 890.0,
        "description": "Никелевые струны 10-46 для электрогитары. Сбалансированный тон и долговечность.",
        "image_url": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=500&q=80",
    },
    {
        "category_slug": "accessories",
        "name": "Boss TU-3 тюнер",
        "price": 7490.0,
        "description": "Педальный хроматический тюнер. Точность ±1 цент, поддержка 7-струнных гитар и бас.",
        "image_url": "https://images.unsplash.com/photo-1598295893369-1918ffaf89a2?w=500&q=80",
    },
    {
        "category_slug": "accessories",
        "name": "Gator Cases чехол для гитары",
        "price": 4990.0,
        "description": "Лёгкий и прочный чехол с мягкой подкладкой. Подходит для большинства электрогитар.",
        "image_url": "https://images.unsplash.com/photo-1507838153414-b4b713384a76?w=500&q=80",
    },
]


def seed():
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        # skip if already seeded
        if db.query(Category).count() > 0:
            print("Already seeded — skipping.")
            return

        # categories
        cat_map: dict[str, Category] = {}
        for data in CATEGORIES:
            cat = Category(name=data["name"], slug=data["slug"])
            db.add(cat)
            db.flush()
            cat_map[data["slug"]] = cat
        print(f"Created {len(CATEGORIES)} categories")

        # products
        for data in PRODUCTS:
            cat = cat_map[data["category_slug"]]
            product = Product(
                name=data["name"],
                price=data["price"],
                description=data["description"],
                image_url=data["image_url"],
                category_id=cat.id,
            )
            db.add(product)

        db.commit()
        print(f"Created {len(PRODUCTS)} products")
        print("Done!")


if __name__ == "__main__":
    seed()
