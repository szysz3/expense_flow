from datetime import datetime
from decimal import Decimal

MOCK_RECEIPTS = {
    "restaurant_receipt": {
        "id": "00000000-0000-4000-8000-000000000001",
        "merchant": {
            "name": "RESTAURACJA PRZYKŁADOWA",
            "address": "ul. Przykładowa 1\n00-001 Warszawa"
        },
        "items": [
            {
                "description": "ZUPA DNIA",
                "quantity": 2.0,
                "total_price": "40.0",
                "category": "groceries"
            },
            {
                "description": "DANIE GŁÓWNE",
                "quantity": 1.0,
                "total_price": "55.0",
                "category": "groceries"
            },
            {
                "description": "FRYTKI",
                "quantity": 2.0,
                "total_price": "20.0",
                "category": "groceries"
            },
            {
                "description": "SURÓWKA",
                "quantity": 2.0,
                "total_price": "16.0",
                "category": "groceries"
            },
            {
                "description": "PIWO",
                "quantity": 1.0,
                "total_price": "12.0",
                "category": "alcoholic_beverages"
            },
            {
                "description": "SOK",
                "quantity": 1.0,
                "total_price": "9.0",
                "category": "groceries"
            }
        ],
        "total": "152.0",
        "transaction_datetime": "2024-06-15T13:00:00",
        "added_datetime": "2025-01-20T12:01:00"
    },
    "supermarket_receipt": {
        "id": "00000000-0000-4000-8000-000000000002",
        "merchant": {
            "name": "Supermarket Testowy sp. z o.o. sp. k.",
            "address": "00-002 Warszawa, ul. Testowa 10"
        },
        "items": [
            {
                "description": "Napój gazowany",
                "quantity": 2.0,
                "total_price": "10.0",
                "category": "groceries"
            },
            {
                "description": "RABAT Napój gazowany",
                "quantity": 1.0,
                "total_price": "1.0",
                "category": "groceries"
            },
            {
                "description": "Piwo puszka",
                "quantity": 4.0,
                "total_price": "14.0",
                "category": "alcoholic_beverages"
            },
            {
                "description": "Torba papierowa",
                "quantity": 1.0,
                "total_price": "1.5",
                "category": "other"
            },
            {
                "description": "Chleb pszenny",
                "quantity": 1.0,
                "total_price": "5.0",
                "category": "groceries"
            },
            {
                "description": "Mleko 1L",
                "quantity": 2.0,
                "total_price": "7.0",
                "category": "groceries"
            },
            {
                "description": "Ser żółty",
                "quantity": 1.0,
                "total_price": "12.0",
                "category": "groceries"
            },
            {
                "description": "Jabłka luz",
                "quantity": 1.25,
                "total_price": "5.0",
                "category": "groceries"
            },
            {
                "description": "Marchew luz",
                "quantity": 0.5,
                "total_price": "2.0",
                "category": "groceries"
            },
            {
                "description": "Makaron 500g",
                "quantity": 1.0,
                "total_price": "6.0",
                "category": "groceries"
            },
            {
                "description": "Jaja 10szt",
                "quantity": 1.0,
                "total_price": "11.0",
                "category": "groceries"
            },
            {
                "description": "Bułka",
                "quantity": 5.0,
                "total_price": "4.5",
                "category": "groceries"
            }
        ],
        "total": "79.0",
        "transaction_datetime": "2025-01-10T12:00:00",
        "added_datetime": "2025-01-20T12:02:00"
    },
    "florist_receipt": {
        "id": "00000000-0000-4000-8000-000000000003",
        "merchant": {
            "name": "Kwiaciarnia Testowa S.A.",
            "address": "ul. Testowa 20, 00-003 Warszawa\nul. Przykładowa 21, 00-004 Warszawa"
        },
        "items": [
            {
                "description": "KWIAT DONICZKOWY",
                "quantity": 0.0,
                "total_price": "45.0",
                "category": "household"
            }
        ],
        "total": "45.0",
        "transaction_datetime": "2025-01-11T12:00:00",
        "added_datetime": "2025-01-20T12:03:00"
    },
    "grocery_receipt1": {
        "id": "00000000-0000-4000-8000-000000000004",
        "merchant": {
            "name": "\"SKLEP\" SP. Z O.O. SP.K",
            "address": "00-005 WARSZAWA 8\nSKLEP NR 1\n00-006 WARSZAWA, UL.PRZYKŁADOWA 2A"
        },
        "items": [
            {
                "description": "WĘDLINA W",
                "quantity": 0.375,
                "total_price": "7.5",
                "category": "groceries"
            }
        ],
        "total": "7.5",
        "transaction_datetime": "2025-01-12T12:00:00",
        "added_datetime": "2025-01-20T12:04:00"
    },
    "grocery_receipt2": {
        "id": "00000000-0000-4000-8000-000000000005",
        "merchant": {
            "name": "\"SKLEP\" SP. Z O.O. SP.K",
            "address": "00-006 WARSZAWA, UL.PRZYKŁADOWA 2A"
        },
        "items": [
            {
                "description": "FILET",
                "quantity": 0.5,
                "total_price": "12.5",
                "category": "groceries"
            },
            {
                "description": "FILET",
                "quantity": 0.6,
                "total_price": "15.0",
                "category": "groceries"
            },
            {
                "description": "SZYNKA W",
                "quantity": 0.2,
                "total_price": "8.0",
                "category": "groceries"
            },
            {
                "description": "KIEŁBASA W",
                "quantity": 0.3,
                "total_price": "9.0",
                "category": "groceries"
            }
        ],
        "total": "44.5",
        "transaction_datetime": "2025-01-12T12:30:00",
        "added_datetime": "2025-01-20T12:05:00"
    },
    "bakery_receipt": {
        "id": "00000000-0000-4000-8000-000000000006",
        "merchant": {
            "name": "CUKIERNIA TESTOWA sp. z o.o.",
            "address": "ul. Testowa 3\n00-007 Warszawa"
        },
        "items": [
            {
                "description": "DROŻDŻÓWKA. (W)",
                "quantity": 1.0,
                "total_price": "5.0",
                "category": "groceries"
            },
            {
                "description": "ROGAL .. (W)",
                "quantity": 1.0,
                "total_price": "6.0",
                "category": "groceries"
            },
            {
                "description": "BUŁKA PSZENNA. (W)",
                "quantity": 4.0,
                "total_price": "4.0",
                "category": "groceries"
            }
        ],
        "total": "15.0",
        "transaction_datetime": "2025-01-13T12:00:00",
        "added_datetime": "2025-01-20T12:06:00"
    },
    "deli_receipt": {
        "id": "00000000-0000-4000-8000-000000000007",
        "merchant": {
            "name": "DELIKATESY PRZYKŁADOWE",
            "address": "00-008 WARSZAWA UL.TESTOWA 12"
        },
        "items": [
            {
                "description": "FILET RYBNY",
                "quantity": 0.5,
                "total_price": "20.0",
                "category": "groceries"
            },
            {
                "description": "PASZTET",
                "quantity": 0.2,
                "total_price": "6.0",
                "category": "groceries"
            },
            {
                "description": "SALAMI",
                "quantity": 0.15,
                "total_price": "9.0",
                "category": "groceries"
            },
            {
                "description": "MIELONKA KONS.",
                "quantity": 1.0,
                "total_price": "8.0",
                "category": "groceries"
            },
            {
                "description": "MIELONKA KONS.",
                "quantity": 1.0,
                "total_price": "8.0",
                "category": "groceries"
            },
            {
                "description": "BUŁKA TARTA",
                "quantity": 1.0,
                "total_price": "4.0",
                "category": "groceries"
            }
        ],
        "total": "55.0",
        "transaction_datetime": "2025-01-14T12:00:00",
        "added_datetime": "2025-01-20T12:07:00"
    },
    "discount_receipt1": {
        "id": "00000000-0000-4000-8000-000000000008",
        "merchant": {
            "name": "DYSKONT SP. Z O.O",
            "address": "UL. PRZYKŁADOWA 3A\n00-009 WARSZAWA"
        },
        "items": [
            {
                "description": "C_CEBULA PĘCZ.",
                "quantity": 1.0,
                "total_price": "3.0",
                "category": "groceries"
            },
            {
                "description": "C_MASŁO 200G",
                "quantity": 2.0,
                "total_price": "16.0",
                "category": "groceries"
            },
            {
                "description": "C_PAPRYKA 250 G",
                "quantity": 1.0,
                "total_price": "7.0",
                "category": "groceries"
            }
        ],
        "total": "26.0",
        "transaction_datetime": "2025-01-15T12:00:00",
        "added_datetime": "2025-01-20T12:08:00"
    },
    "drugstore_receipt": {
        "id": "00000000-0000-4000-8000-000000000009",
        "merchant": {
            "name": "Drogeria Testowa Sklep nr 1",
            "address": "ul. Testowa 8\n00-010 Warszawa"
        },
        "items": [
            {
                "description": "PŁATKI KOSMETYCZNE",
                "quantity": 1.0,
                "total_price": "5.0",
                "category": "personal_care"
            },
            {
                "description": "PŁYN DO PODŁÓG",
                "quantity": 1.0,
                "total_price": "10.0",
                "category": "household"
            },
            {
                "description": "SZAMPON",
                "quantity": 1.0,
                "total_price": "15.0",
                "category": "personal_care"
            }
        ],
        "total": "30.0",
        "transaction_datetime": "2025-01-15T12:30:00",
        "added_datetime": "2025-01-20T12:09:00"
    },
    "discount_receipt2": {
        "id": "00000000-0000-4000-8000-000000000010",
        "merchant": {
            "name": "Dyskont Sp. z O. O.",
            "address": "Przykładowa 30, 00-011 Warszawa"
        },
        "items": [
            {
                "description": "C_TWARÓG 250G",
                "quantity": 1.0,
                "total_price": "5.0",
                "category": "groceries"
            },
            {
                "description": "C_SEREK 180G",
                "quantity": 2.0,
                "total_price": "6.0",
                "category": "groceries"
            },
            {
                "description": "C_KUKURYDZA 340/285 G",
                "quantity": 1.0,
                "total_price": "4.0",
                "category": "groceries"
            },
            {
                "description": "C_POMARAŃCZE",
                "quantity": 1.5,
                "total_price": "12.0",
                "category": "groceries"
            },
            {
                "description": "A_ZAPALNICZKA",
                "quantity": 1.0,
                "total_price": "4.0",
                "category": "other"
            }
        ],
        "total": "31.0",
        "transaction_datetime": "2025-01-16T12:00:00",
        "added_datetime": "2025-01-20T12:10:00"
    },
    "clothing_receipt": {
        "id": "00000000-0000-4000-8000-000000000011",
        "merchant": {
            "name": "Odzież Testowa S.A.",
            "address": "00-012 Warszawa\nPrzykładowa 141"
        },
        "items": [
            {
                "description": "KOSZULKA",
                "quantity": 1.0,
                "total_price": "40.0",
                "category": "clothing"
            }
        ],
        "total": "40.0",
        "transaction_datetime": "2025-01-17T12:00:00",
        "added_datetime": "2025-01-20T12:11:00"
    }
}

# Helper functions for testing
def get_receipts_by_category(category):
    """Get all items from receipts with specified category"""
    items = []
    for receipt in MOCK_RECEIPTS.values():
        for item in receipt['items']:
            if item['category'] == category:
                items.append(item)
    return items

def get_receipts_by_date_range(start_date, end_date):
    """Get all receipts within specified date range"""
    receipts = []
    for receipt in MOCK_RECEIPTS.values():
        receipt_date = datetime.fromisoformat(receipt['transaction_datetime'])
        if start_date <= receipt_date <= end_date:
            receipts.append(receipt)
    return receipts

def get_receipts_by_merchant(merchant_name):
    """Get all receipts from specified merchant"""
    return [
        receipt for receipt in MOCK_RECEIPTS.values()
        if merchant_name.lower() in receipt['merchant']['name'].lower()
    ]

def calculate_total_for_items(items):
    """Calculate total price for list of items"""
    return str(sum(Decimal(item['total_price']) for item in items))

# Test data constants
TEST_MERCHANTS = {
    'DRUGSTORE': 'Drogeria Testowa Sklep nr 1',
    'SUPERMARKET': 'Supermarket Testowy sp. z o.o. sp. k.',
    'DISCOUNT': 'DYSKONT SP. Z O.O',
    'BAKERY': 'CUKIERNIA TESTOWA sp. z o.o.',
    'FLORIST': 'Kwiaciarnia Testowa S.A.',
    'CLOTHING': 'Odzież Testowa S.A.'
}

TEST_DATES = {
    'START_DATE': datetime(2025, 1, 10),
    'END_DATE': datetime(2025, 1, 17),
    'SPECIFIC_DATE': datetime(2025, 1, 15, 12, 30)
}

TEST_CATEGORIES = [
    'groceries',
    'alcoholic_beverages',
    'personal_care',
    'household',
    'clothing',
    'other'
]