#!/usr/bin/env python3
"""
Kafka Producer - Gelişmiş E-ticaret Veri Üretici
Kompleks, gerçekçi ve sürekli değişen veriler üretir.
"""

import json
import time
import random
import uuid
from datetime import datetime, timedelta
from decimal import Decimal
from kafka import KafkaProducer
from kafka.errors import KafkaError
import logging
from faker import Faker
import numpy as np

# Logging ayarları
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Faker instance (Türkçe locale)
fake = Faker('tr_TR')
Faker.seed(0)  # Tekrarlanabilirlik için

# Genişletilmiş ürün kataloğu
PRODUCTS = [
    {"id": 1, "name": "iPhone 15 Pro", "category": "Elektronik", "subcategory": "Telefon", "brand": "Apple", "price": 45999.99, "rating": 4.8, "stock": 50},
    {"id": 2, "name": "Samsung Galaxy S24", "category": "Elektronik", "subcategory": "Telefon", "brand": "Samsung", "price": 34999.99, "rating": 4.7, "stock": 75},
    {"id": 3, "name": "MacBook Pro M3", "category": "Bilgisayar", "subcategory": "Laptop", "brand": "Apple", "price": 89999.99, "rating": 4.9, "stock": 30},
    {"id": 4, "name": "AirPods Pro", "category": "Elektronik", "subcategory": "Kulaklık", "brand": "Apple", "price": 8999.99, "rating": 4.6, "stock": 200},
    {"id": 5, "name": "Nike Air Max", "category": "Giyim", "subcategory": "Ayakkabı", "brand": "Nike", "price": 3499.99, "rating": 4.5, "stock": 150},
    {"id": 6, "name": "Adidas Ultraboost", "category": "Giyim", "subcategory": "Ayakkabı", "brand": "Adidas", "price": 3999.99, "rating": 4.7, "stock": 120},
    {"id": 7, "name": "Sony WH-1000XM5", "category": "Elektronik", "subcategory": "Kulaklık", "brand": "Sony", "price": 12999.99, "rating": 4.8, "stock": 80},
    {"id": 8, "name": "Dell XPS 15", "category": "Bilgisayar", "subcategory": "Laptop", "brand": "Dell", "price": 59999.99, "rating": 4.6, "stock": 45},
    {"id": 9, "name": "iPad Air", "category": "Elektronik", "subcategory": "Tablet", "brand": "Apple", "price": 24999.99, "rating": 4.7, "stock": 90},
    {"id": 10, "name": "Samsung 4K TV", "category": "Elektronik", "subcategory": "Televizyon", "brand": "Samsung", "price": 19999.99, "rating": 4.5, "stock": 60},
    {"id": 11, "name": "Levi's Jeans", "category": "Giyim", "subcategory": "Pantolon", "brand": "Levi's", "price": 899.99, "rating": 4.4, "stock": 300},
    {"id": 12, "name": "Zara Kaban", "category": "Giyim", "subcategory": "Dış Giyim", "brand": "Zara", "price": 1999.99, "rating": 4.3, "stock": 100},
    {"id": 13, "name": "Canon EOS R6", "category": "Elektronik", "subcategory": "Kamera", "brand": "Canon", "price": 79999.99, "rating": 4.9, "stock": 25},
    {"id": 14, "name": "PlayStation 5", "category": "Oyun", "subcategory": "Konsol", "brand": "Sony", "price": 24999.99, "rating": 4.8, "stock": 70},
    {"id": 15, "name": "Xbox Series X", "category": "Oyun", "subcategory": "Konsol", "brand": "Microsoft", "price": 22999.99, "rating": 4.7, "stock": 65},
    {"id": 16, "name": "Nintendo Switch", "category": "Oyun", "subcategory": "Konsol", "brand": "Nintendo", "price": 11999.99, "rating": 4.6, "stock": 85},
    {"id": 17, "name": "Apple Watch Series 9", "category": "Elektronik", "subcategory": "Akıllı Saat", "brand": "Apple", "price": 12999.99, "rating": 4.7, "stock": 110},
    {"id": 18, "name": "Dyson V15", "category": "Ev & Yaşam", "subcategory": "Elektrikli Süpürge", "brand": "Dyson", "price": 24999.99, "rating": 4.8, "stock": 40},
    {"id": 19, "name": "Nespresso Makinesi", "category": "Ev & Yaşam", "subcategory": "Kahve Makinesi", "brand": "Nespresso", "price": 4999.99, "rating": 4.5, "stock": 130},
    {"id": 20, "name": "KitchenAid Mikser", "category": "Ev & Yaşam", "subcategory": "Mutfak Aleti", "brand": "KitchenAid", "price": 8999.99, "rating": 4.6, "stock": 55},
]

# Müşteri segmentleri ve özellikleri
CUSTOMER_SEGMENTS = {
    "VIP": {"discount_rate": 0.15, "free_shipping_threshold": 500, "loyalty_points_multiplier": 2.0},
    "Premium": {"discount_rate": 0.10, "free_shipping_threshold": 800, "loyalty_points_multiplier": 1.5},
    "Regular": {"discount_rate": 0.05, "free_shipping_threshold": 1200, "loyalty_points_multiplier": 1.0},
    "New": {"discount_rate": 0.0, "free_shipping_threshold": 1500, "loyalty_points_multiplier": 0.5},
}

# Şehirler ve bölge bilgileri
CITIES = [
    {"name": "İstanbul", "region": "Marmara", "population": 15000000, "avg_income": 8500},
    {"name": "Ankara", "region": "İç Anadolu", "population": 5500000, "avg_income": 7500},
    {"name": "İzmir", "region": "Ege", "population": 4400000, "avg_income": 7200},
    {"name": "Bursa", "region": "Marmara", "population": 3000000, "avg_income": 6800},
    {"name": "Antalya", "region": "Akdeniz", "population": 2500000, "avg_income": 6500},
    {"name": "Adana", "region": "Akdeniz", "population": 2200000, "avg_income": 6000},
    {"name": "Gaziantep", "region": "Güneydoğu", "population": 2100000, "avg_income": 5800},
    {"name": "Konya", "region": "İç Anadolu", "population": 2200000, "avg_income": 5700},
    {"name": "Kayseri", "region": "İç Anadolu", "population": 1400000, "avg_income": 6200},
    {"name": "Eskişehir", "region": "İç Anadolu", "population": 900000, "avg_income": 7000},
]

# Ödeme yöntemleri ve özellikleri
PAYMENT_METHODS = {
    "Kredi Kartı": {"fee_rate": 0.025, "processing_time": 1},
    "Banka Kartı": {"fee_rate": 0.015, "processing_time": 1},
    "Kapıda Ödeme": {"fee_rate": 0.0, "processing_time": 3},
    "Havale/EFT": {"fee_rate": 0.0, "processing_time": 2},
    "Dijital Cüzdan": {"fee_rate": 0.01, "processing_time": 0},
}

# Kargo firmaları ve özellikleri
SHIPPING_COMPANIES = {
    "Yurtiçi Kargo": {"base_cost": 29.99, "speed_days": 2, "reliability": 0.95},
    "MNG Kargo": {"base_cost": 39.99, "speed_days": 1, "reliability": 0.92},
    "Aras Kargo": {"base_cost": 34.99, "speed_days": 2, "reliability": 0.94},
    "PTT Kargo": {"base_cost": 24.99, "speed_days": 3, "reliability": 0.90},
    "Sürat Kargo": {"base_cost": 44.99, "speed_days": 1, "reliability": 0.93},
}

# Kampanyalar
CAMPAIGNS = [
    {"name": "Black Friday", "discount_percentage": 0.30, "active": False},
    {"name": "Yaz İndirimleri", "discount_percentage": 0.20, "active": True},
    {"name": "Yeni Müşteri İndirimi", "discount_percentage": 0.15, "active": True},
    {"name": "VIP Özel Fırsat", "discount_percentage": 0.25, "active": True},
    {"name": "Kategori İndirimi", "discount_percentage": 0.10, "active": True},
    {"name": "Ücretsiz Kargo", "discount_percentage": 0.0, "active": True},
]

# İndirim kodları
PROMO_CODES = [
    {"code": "WELCOME10", "discount": 0.10, "min_purchase": 200, "max_discount": 500},
    {"code": "SUMMER20", "discount": 0.20, "min_purchase": 500, "max_discount": 1000},
    {"code": "VIP25", "discount": 0.25, "min_purchase": 1000, "max_discount": 2000},
    {"code": "FREESHIP", "discount": 0.0, "free_shipping": True, "min_purchase": 150},
    {"code": "FLASH30", "discount": 0.30, "min_purchase": 800, "max_discount": 1500},
]


class ComplexDataGenerator:
    """Kompleks ve gerçekçi veri üretici sınıfı"""
    
    def __init__(self):
        self.customer_pool = {}  # Müşteri havuzu (tekrar eden müşteriler için)
        self.product_stats = {}  # Ürün istatistikleri
        self.session_id = str(uuid.uuid4())
        
    def generate_customer(self):
        """Kompleks müşteri profili oluşturur"""
        # %30 ihtimalle mevcut müşteriyi seç
        if random.random() < 0.3 and len(self.customer_pool) > 0:
            customer_id = random.choice(list(self.customer_pool.keys()))
            customer_data = self.customer_pool[customer_id].copy()
            customer_data["is_returning_customer"] = True
            customer_data["total_orders"] += 1
        else:
            # Yeni müşteri
            customer_id = fake.random_int(min=10000, max=99999)
            customer_data = {
                "customer_id": customer_id,
                "customer_name": fake.name(),
                "customer_email": fake.email(),
                "customer_phone": fake.phone_number(),
                "customer_age": fake.random_int(min=18, max=75),
                "customer_gender": random.choice(["Erkek", "Kadın", "Belirtmek İstemiyor"]),
                "registration_date": (datetime.now() - timedelta(days=random.randint(1, 1000))).isoformat(),
                "total_orders": 1,
                "is_returning_customer": False,
                "loyalty_points": 0,
                "customer_segment": random.choice(list(CUSTOMER_SEGMENTS.keys())),
            }
            self.customer_pool[customer_id] = customer_data.copy()
        
        # Müşteri lokasyonu
        city_data = random.choice(CITIES)
        customer_data["customer_city"] = city_data["name"]
        customer_data["customer_region"] = city_data["region"]
        customer_data["customer_postal_code"] = fake.postcode()
        customer_data["customer_address"] = fake.address()
        
        return customer_data
    
    def generate_product_data(self, product):
        """Ürün için detaylı veri oluşturur"""
        # Ürün istatistiklerini güncelle
        if product["id"] not in self.product_stats:
            self.product_stats[product["id"]] = {
                "views": 0,
                "purchases": 0,
                "total_revenue": 0.0,
            }
        
        self.product_stats[product["id"]]["purchases"] += 1
        
        # Dinamik fiyatlandırma (stok azaldıkça fiyat artabilir)
        stock_ratio = product["stock"] / 100.0
        price_multiplier = 1.0 + (1.0 - stock_ratio) * 0.1  # Stok azaldıkça %10'a kadar artış
        
        return {
            "product_id": product["id"],
            "product_name": product["name"],
            "product_sku": f"SKU-{product['brand'][:3].upper()}-{product['id']:04d}-{fake.random_int(100, 999)}",
            "category": product["category"],
            "subcategory": product["subcategory"],
            "brand": product["brand"],
            "product_rating": round(product["rating"] + random.uniform(-0.2, 0.1), 2),
            "product_reviews_count": fake.random_int(min=50, max=5000),
            "stock_quantity": max(0, product["stock"] - random.randint(0, 5)),
            "unit_price": round(product["price"] * price_multiplier, 2),
            "manufacturer": f"{product['brand']} Manufacturing",
            "warranty_period_months": random.choice([12, 24, 36]),
            "product_color": fake.color_name(),
            "product_size": random.choice(["XS", "S", "M", "L", "XL", "XXL", "Tek Boy"]) if product["category"] == "Giyim" else "Standart",
        }
    
    def generate_order_details(self, product_data, quantity, customer_data):
        """Sipariş detaylarını oluşturur"""
        unit_price = product_data["unit_price"]
        subtotal = unit_price * quantity
        
        # Müşteri segmentine göre indirim
        segment = CUSTOMER_SEGMENTS[customer_data["customer_segment"]]
        segment_discount = subtotal * segment["discount_rate"]
        
        # Kampanya indirimi
        campaign_discount = 0.0
        campaign_name = None
        if random.random() < 0.4:  # %40 ihtimalle kampanya
            campaign = random.choice([c for c in CAMPAIGNS if c["active"]])
            campaign_name = campaign["name"]
            campaign_discount = subtotal * campaign["discount_percentage"]
        
        # Promo kod indirimi
        promo_discount = 0.0
        promo_code = None
        free_shipping_from_promo = False
        if random.random() < 0.25:  # %25 ihtimalle promo kod
            promo = random.choice(PROMO_CODES)
            if subtotal >= promo.get("min_purchase", 0):
                promo_code = promo["code"]
                if promo.get("free_shipping"):
                    free_shipping_from_promo = True
                else:
                    promo_discount = min(subtotal * promo["discount"], promo.get("max_discount", subtotal))
        
        total_discount = segment_discount + campaign_discount + promo_discount
        
        # Kargo ücreti
        shipping_cost = 0.0
        if subtotal >= segment["free_shipping_threshold"] or free_shipping_from_promo:
            shipping_cost = 0.0
            shipping_type = "Ücretsiz Kargo"
        else:
            shipping_company = random.choice(list(SHIPPING_COMPANIES.keys()))
            shipping_info = SHIPPING_COMPANIES[shipping_company]
            # Ağırlığa göre kargo ücreti (ürün fiyatına bağlı)
            weight_factor = max(1.0, unit_price / 10000)
            shipping_cost = round(shipping_info["base_cost"] * weight_factor, 2)
            shipping_type = shipping_company
        
        # Vergi hesaplama (KDV %20)
        tax_rate = 0.20
        taxable_amount = subtotal - total_discount + shipping_cost
        tax_amount = round(taxable_amount * tax_rate / (1 + tax_rate), 2)
        
        total_amount = round(subtotal - total_discount + shipping_cost, 2)
        
        return {
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": round(subtotal, 2),
            "segment_discount": round(segment_discount, 2),
            "campaign_discount": round(campaign_discount, 2),
            "campaign_name": campaign_name,
            "promo_code": promo_code,
            "promo_discount": round(promo_discount, 2),
            "total_discount": round(total_discount, 2),
            "discount_percentage": round((total_discount / subtotal * 100) if subtotal > 0 else 0, 2),
            "shipping_cost": shipping_cost,
            "shipping_type": shipping_type,
            "tax_rate": tax_rate,
            "tax_amount": tax_amount,
            "total_amount": total_amount,
        }
    
    def generate_payment_info(self, total_amount, customer_data):
        """Ödeme bilgilerini oluşturur"""
        payment_method = random.choice(list(PAYMENT_METHODS.keys()))
        payment_info = PAYMENT_METHODS[payment_method]
        
        # Yüksek tutarlı siparişlerde kredi kartı daha yaygın
        if total_amount > 5000:
            payment_method = random.choices(
                ["Kredi Kartı", "Banka Kartı", "Kapıda Ödeme"],
                weights=[60, 30, 10]
            )[0]
            payment_info = PAYMENT_METHODS[payment_method]
        
        return {
            "payment_method": payment_method,
            "payment_fee": round(total_amount * payment_info["fee_rate"], 2),
            "payment_processing_time_hours": payment_info["processing_time"],
            "payment_status": random.choice(["Başarılı", "Beklemede", "Başarısız"]) if payment_method != "Kapıda Ödeme" else "Beklemede",
            "transaction_id": fake.uuid4(),
            "payment_provider": random.choice(["iPara", "PayTR", "BKM Express", "Garanti Bankası", "İş Bankası"]),
        }
    
    def generate_shipping_info(self, shipping_type, city_name):
        """Lojistik bilgilerini oluşturur"""
        shipping_company = shipping_type if shipping_type != "Ücretsiz Kargo" else random.choice(list(SHIPPING_COMPANIES.keys()))
        shipping_data = SHIPPING_COMPANIES.get(shipping_company, SHIPPING_COMPANIES["Yurtiçi Kargo"])
        
        estimated_delivery = datetime.now() + timedelta(days=shipping_data["speed_days"])
        
        return {
            "shipping_company": shipping_company,
            "tracking_number": f"TR{random.randint(1000000000, 9999999999)}",
            "estimated_delivery_date": estimated_delivery.isoformat(),
            "shipping_status": random.choice(["Hazırlanıyor", "Kargoya Verildi", "Yolda", "Dağıtım Merkezinde", "Teslim Edildi"]),
            "delivery_address": fake.address(),
            "delivery_notes": fake.sentence() if random.random() < 0.3 else None,
            "requires_signature": random.choice([True, False]),
        }
    
    def generate_behavioral_data(self, customer_data, product_data, order_details):
        """Müşteri davranış verilerini oluşturur"""
        # Sayısal veriler
        session_duration = round(random.uniform(30, 1800), 2)  # Saniye
        pages_viewed = random.randint(1, 15)
        cart_abandonment_rate = random.uniform(0.1, 0.4)
        clicked_ads = random.randint(0, 5)
        time_to_purchase_minutes = round(random.uniform(2, 120), 2)
        
        # Sözel veriler
        referrer_source = random.choice([
            "Google Arama", "Google Reklam", "Facebook", "Instagram", 
            "Direkt Erişim", "E-posta Kampanyası", "Affiliate", "Diğer"
        ])
        
        device_type = random.choices(
            ["Desktop", "Mobile", "Tablet"],
            weights=[40, 55, 5]
        )[0]
        
        browser = random.choice(["Chrome", "Safari", "Firefox", "Edge", "Opera"]) if device_type == "Desktop" else random.choice(["Chrome Mobile", "Safari Mobile", "Samsung Internet"])
        
        operating_system = random.choice(["Windows", "macOS", "Linux"]) if device_type == "Desktop" else random.choice(["iOS", "Android"])
        
        return {
            "session_duration_seconds": session_duration,
            "pages_viewed": pages_viewed,
            "cart_abandonment_rate": round(cart_abandonment_rate, 3),
            "clicked_ads_count": clicked_ads,
            "time_to_purchase_minutes": time_to_purchase_minutes,
            "referrer_source": referrer_source,
            "device_type": device_type,
            "browser": browser,
            "operating_system": operating_system,
            "ip_address": fake.ipv4(),
            "user_agent": fake.user_agent(),
            "language": random.choice(["tr-TR", "en-US", "de-DE", "fr-FR"]),
        }
    
    def generate_order(self):
        """Kompleks sipariş verisi oluşturur"""
        # Zaman damgası (son 7 gün içinde, gerçek zamanlı dağılımla)
        now = datetime.now()
        # Günün saatine göre yoğunluk (10-22 arası daha yoğun)
        hour = now.hour
        if 10 <= hour <= 22:
            time_range_hours = random.randint(0, 12)
        else:
            time_range_hours = random.randint(12, 168)
        
        order_time = now - timedelta(
            hours=time_range_hours,
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59)
        )
        
        # Müşteri oluştur
        customer_data = self.generate_customer()
        
        # Ürün seçimi (popüler ürünler daha fazla seçilir)
        product_weights = [p["rating"] * random.uniform(0.8, 1.2) for p in PRODUCTS]
        product = random.choices(PRODUCTS, weights=product_weights)[0]
        
        # Miktar (çoğu sipariş 1-3 arası, nadiren daha fazla)
        quantity = random.choices(
            [1, 2, 3, 4, 5],
            weights=[50, 25, 15, 7, 3]
        )[0]
        
        # Ürün verileri
        product_data = self.generate_product_data(product)
        
        # Sipariş detayları
        order_details = self.generate_order_details(product_data, quantity, customer_data)
        
        # Ödeme bilgileri
        payment_info = self.generate_payment_info(order_details["total_amount"], customer_data)
        
        # Lojistik bilgileri
        shipping_info = self.generate_shipping_info(order_details["shipping_type"], customer_data["customer_city"])
        
        # Davranış verileri
        behavioral_data = self.generate_behavioral_data(customer_data, product_data, order_details)
        
        # Loyalty points hesaplama
        segment = CUSTOMER_SEGMENTS[customer_data["customer_segment"]]
        loyalty_points = int(order_details["total_amount"] / 10 * segment["loyalty_points_multiplier"])
        customer_data["loyalty_points"] += loyalty_points
        
        # Sipariş durumu
        order_status_weights = {
            "Tamamlandı": 60,
            "Kargoda": 20,
            "Hazırlanıyor": 15,
            "İptal": 3,
            "İade": 2,
        }
        order_status = random.choices(
            list(order_status_weights.keys()),
            weights=list(order_status_weights.values())
        )[0]
        
        # Ana sipariş objesi
        order = {
            # Temel bilgiler
            "order_id": f"ORD-{random.randint(100000, 999999)}",
            "order_uuid": str(uuid.uuid4()),
            "timestamp": order_time.isoformat(),
            "order_date": order_time.strftime("%Y-%m-%d"),
            "order_time": order_time.strftime("%H:%M:%S"),
            "order_day_of_week": order_time.strftime("%A"),
            "order_month": order_time.strftime("%B"),
            "order_quarter": f"Q{(order_time.month - 1) // 3 + 1}",
            "order_status": order_status,
            "order_priority": random.choice(["Normal", "Acil", "VIP"]) if customer_data["customer_segment"] in ["VIP", "Premium"] else "Normal",
            
            # Müşteri bilgileri (sözel ve sayısal)
            **{k: v for k, v in customer_data.items() if k != "customer_id"},
            "customer_id": customer_data["customer_id"],
            
            # Ürün bilgileri (sözel ve sayısal)
            **product_data,
            
            # Sipariş detayları (sayısal)
            **order_details,
            
            # Ödeme bilgileri (sözel ve sayısal)
            **payment_info,
            
            # Lojistik bilgileri (sözel ve sayısal)
            **shipping_info,
            
            # Davranış verileri (sözel ve sayısal)
            **behavioral_data,
            
            # Ekstra sayısal metrikler
            "profit_margin_percentage": round(random.uniform(15, 35), 2),
            "customer_satisfaction_score": round(random.uniform(3.5, 5.0), 2),
            "return_probability": round(random.uniform(0.01, 0.15), 3),
            "upsell_opportunity_score": round(random.uniform(0.0, 1.0), 3),
            "recommendation_score": round(random.uniform(0.6, 1.0), 3),
            
            # Ekstra sözel veriler
            "order_notes": fake.sentence() if random.random() < 0.2 else None,
            "customer_feedback": fake.text(max_nb_chars=200) if random.random() < 0.1 else None,
            "special_instructions": fake.sentence() if random.random() < 0.15 else None,
            "promotion_channel": random.choice(["Email", "SMS", "Push", "Banner", "Yok"]) if order_details["campaign_name"] else "Yok",
            
            # Session bilgisi
            "session_id": self.session_id,
            "request_id": str(uuid.uuid4()),
        }
        
        return order


def main():
    """Ana fonksiyon - Kafka'ya sürekli kompleks veri gönderir."""
    # Kafka Producer oluştur
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda v: json.dumps(v, ensure_ascii=False, default=str).encode('utf-8'),
        key_serializer=lambda k: k.encode('utf-8') if k else None,
        acks='all',
        retries=3,
        max_in_flight_requests_per_connection=1,
        compression_type='gzip',  # Veri sıkıştırma
    )
    
    topic = 'ecommerce-orders'
    
    # Veri üretici
    generator = ComplexDataGenerator()
    
    logger.info(f"Kafka Producer başlatıldı. Topic: {topic}")
    logger.info("Kompleks sipariş verileri üretilmeye başlandı...")
    logger.info("Veriler hem sayısal hem sözel içerik içermektedir.")
    
    try:
        order_count = 0
        while True:
            # Kompleks sipariş oluştur
            order = generator.generate_order()
            
            # Kafka'ya gönder
            future = producer.send(
                topic,
                key=order["order_id"],
                value=order
            )
            
            # Gönderim sonucunu kontrol et
            try:
                record_metadata = future.get(timeout=10)
                order_count += 1
                
                # Her 10 siparişte bir özet log
                if order_count % 10 == 0:
                    logger.info(
                        f"[{order_count}] Toplam sipariş - "
                        f"Son: {order['order_id']} | "
                        f"Müşteri: {order['customer_segment']} | "
                        f"Tutar: {order['total_amount']:.2f} TL | "
                        f"Ürün: {order['product_name']}"
                    )
                else:
                    logger.info(
                        f"[{order_count}] Sipariş: {order['order_id']} - "
                        f"{order['product_name']} x{order['quantity']} - "
                        f"{order['total_amount']:.2f} TL - "
                        f"P:{record_metadata.partition} O:{record_metadata.offset}"
                    )
            except KafkaError as e:
                logger.error(f"Kafka hatası: {e}")
            
            # Dinamik bekleme süresi (yoğun saatlerde daha sık)
            current_hour = datetime.now().hour
            if 10 <= current_hour <= 22:
                wait_time = random.uniform(0.3, 1.5)  # Yoğun saatler
            else:
                wait_time = random.uniform(1.0, 4.0)  # Sakin saatler
            
            time.sleep(wait_time)
            
    except KeyboardInterrupt:
        logger.info("\nProducer durduruluyor...")
    finally:
        producer.close()
        logger.info("Producer kapatıldı.")


if __name__ == "__main__":
    main()
