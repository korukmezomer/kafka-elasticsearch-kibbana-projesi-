# Kafka - Elasticsearch - Kibana Veri Akışı Projesi

Bu proje, Kafka, Elasticsearch ve Kibana kullanarak gerçek zamanlı e-ticaret sipariş verilerinin işlendiği bir veri akışı uygulamasıdır.

## 🏗️ Mimari

```
Producer (Python) → Kafka → Consumer (Python) → Elasticsearch → Kibana
```

1. **Producer**: Sürekli olarak gerçekçi e-ticaret sipariş verileri üretir ve Kafka'ya gönderir
2. **Kafka**: Veri akışını yönetir ve buffer görevi görür
3. **Consumer**: Kafka'dan verileri okur ve Elasticsearch'e yazar
4. **Elasticsearch**: Verileri saklar ve arama/analiz için optimize eder
5. **Kibana**: Elasticsearch verilerini görselleştirir ve dashboard'lar oluşturur

## 📋 Gereksinimler

- Docker ve Docker Compose
- Python 3.8+
- pip

## 🚀 Kurulum ve Çalıştırma

### Hızlı Başlangıç (Önerilen)

Tüm servisleri otomatik başlatmak için:

```bash
./run.sh
```

Bu script şunları yapar:
1. Docker servislerini başlatır (Kafka, Zookeeper, Elasticsearch, Kibana)
2. Servislerin hazır olmasını bekler
3. Python bağımlılıklarını yükler
4. Consumer'ı arka planda başlatır
5. Producer'ı başlatır

Producer'ı durdurmak için `Ctrl+C` kullanın. Tüm servisleri durdurmak için:

```bash
./stop.sh
```

### Manuel Kurulum

#### 1. Docker Servislerini Başlat

```bash
docker-compose up -d
```

Bu komut şu servisleri başlatır:
- **Zookeeper** (port 2181)
- **Kafka** (port 9092)
- **Elasticsearch** (port 9200)
- **Kibana** (port 5601)

Servislerin hazır olması için birkaç dakika bekleyin. Durumu kontrol etmek için:

```bash
docker-compose ps
```

#### 2. Python Bağımlılıklarını Yükle

```bash
pip install -r requirements.txt
```

#### 3. Consumer'ı Başlat

Kafka'dan veri okuyup Elasticsearch'e yazan consumer'ı başlatın:

```bash
python consumer.py
```

Bu script arka planda çalışmaya devam edecektir.

#### 4. Producer'ı Başlat

Yeni bir terminal açın ve veri üreticiyi başlatın:

```bash
python producer.py
```

Producer sürekli olarak sipariş verileri üretecek ve Kafka'ya gönderecektir. Durdurmak için `Ctrl+C` kullanın.

## 📊 Kibana'da Veri Görselleştirme

**Adım adım dashboard oluşturma kılavuzu için `KIBANA_DASHBOARD_KILAVUZU.md` dosyasına bakın!**

**Genel kullanım için `KIBANA_KULLANIM.md` dosyasına bakın!**

### Hızlı Başlangıç

1. **Kibana'ya girin**: http://localhost:5601

2. **Index Pattern Oluşturun**:
   - Sol menü → **Stack Management** → **Index Patterns**
   - **Create index pattern** → `ecommerce-orders` yazın
   - **Next step** → Time field: `timestamp` seçin
   - **Create index pattern**

3. **Verileri Keşfedin**:
   - Sol menü → **Discover**
   - Index pattern: `ecommerce-orders` seçin
   - Verileri görebilirsiniz!

4. **Görselleştirmeler Oluşturun**:
   - Sol menü → **Analytics** → **Visualize Library** → **Create visualization**
   - **Lens** seçin
   - Görselleştirmeler oluşturun (detaylar için `KIBANA_KULLANIM.md` dosyasına bakın)

### Örnek Görselleştirmeler

Detaylı adımlar için `KIBANA_KULLANIM.md` dosyasına bakın:
- Toplam Sipariş Sayısı (Metric)
- Toplam Gelir (Metric)
- Kategoriye Göre Dağılım (Pie Chart)
- En Çok Satılan Ürünler (Bar Chart)
- Şehirlere Göre Dağılım (Bar Chart)
- Zaman İçinde Sipariş Trendi (Line Chart)
- Ve daha fazlası...

### 3. Discover ile Veri Görüntüleme

1. Sol menüden **Discover** seçin
2. Index pattern olarak `ecommerce-orders` seçin
3. Gelen sipariş verilerini görebilirsiniz

### 4. Dashboard Oluşturma

1. Sol menüden **Dashboard** → **Create dashboard** seçin
2. **Create visualization** ile aşağıdaki görselleştirmeleri oluşturun:

#### Önerilen Görselleştirmeler:

**a) Toplam Sipariş Sayısı (Metric)**
- Aggregation: Count
- Metric: Count of records

**b) Toplam Gelir (Metric)**
- Aggregation: Sum
- Field: total_amount

**c) Kategoriye Göre Sipariş Dağılımı (Pie Chart)**
- Aggregation: Terms
- Field: category.keyword

**d) En Çok Satılan Ürünler (Bar Chart)**
- Aggregation: Terms
- Field: product_name.keyword
- Size: 10

**e) Şehirlere Göre Sipariş Dağılımı (Bar Chart)**
- Aggregation: Terms
- Field: customer_city.keyword

**f) Zaman İçinde Sipariş Trendi (Line Chart)**
- X-axis: Date Histogram
- Field: timestamp
- Interval: 1 hour
- Y-axis: Count

**g) Ödeme Yöntemlerine Göre Dağılım (Pie Chart)**
- Aggregation: Terms
- Field: payment_method.keyword

**h) Ortalama Sipariş Tutarı (Metric)**
- Aggregation: Average
- Field: total_amount

**i) Kargo Firmalarına Göre Dağılım (Bar Chart)**
- Aggregation: Terms
- Field: shipping_company.keyword

**j) Sipariş Durumları (Pie Chart)**
- Aggregation: Terms
- Field: order_status.keyword

### 5. Dashboard'u Kaydetme

Tüm görselleştirmeleri oluşturduktan sonra:
1. Dashboard'u kaydedin
2. Dashboard'u yenileyerek gerçek zamanlı verileri görüntüleyin

## 📈 Örnek Analizler

Kibana'da şu analizleri yapabilirsiniz:

1. **En çok sipariş verilen ürünler**: Product name'e göre gruplama
2. **En karlı kategoriler**: Category'ye göre toplam gelir
3. **En yoğun sipariş saatleri**: Timestamp'e göre saatlik dağılım
4. **Şehirlere göre sipariş dağılımı**: Customer city analizi
5. **Ödeme yöntemleri tercihleri**: Payment method dağılımı
6. **Ortalama sipariş tutarı**: Total amount ortalaması
7. **İndirim kullanımı**: Discount > 0 olan siparişler
8. **Kargo firması performansı**: Shipping company analizi

## 🔍 Veri Yapısı

Producer, çok zengin ve kompleks veriler üretir. Her sipariş verisi **70+ alan** içerir:

### Sayısal Veriler:
- Fiyat ve tutar bilgileri (subtotal, discount, tax, total_amount)
- Müşteri metrikleri (age, total_orders, loyalty_points)
- Ürün metrikleri (rating, reviews_count, stock_quantity)
- Davranış metrikleri (session_duration, pages_viewed, cart_abandonment_rate)
- Performans skorları (satisfaction_score, recommendation_score, upsell_score)
- İstatistiksel değerler (profit_margin, return_probability)

### Sözel Veriler:
- Müşteri bilgileri (name, email, phone, address, gender)
- Ürün detayları (name, SKU, brand, manufacturer, color, size)
- Lojistik bilgileri (tracking_number, delivery_address, shipping_status)
- Kampanya ve promosyonlar (campaign_name, promo_code, promotion_channel)
- Davranış verileri (referrer_source, device_type, browser, OS, IP)
- Notlar ve yorumlar (order_notes, customer_feedback, special_instructions)

### Örnek Veri:
```json
{
  "order_id": "ORD-692711",
  "order_uuid": "a72b1d12-458b-45bb-8ac3-45ed9ad4cefd",
  "timestamp": "2026-01-11T08:25:55",
  "customer_name": "Ahmet Yılmaz",
  "customer_email": "ahmet@example.com",
  "customer_age": 35,
  "customer_segment": "Premium",
  "product_name": "iPhone 15 Pro",
  "product_sku": "SKU-APP-0001-123",
  "category": "Elektronik",
  "subcategory": "Telefon",
  "brand": "Apple",
  "quantity": 2,
  "unit_price": 45999.99,
  "total_amount": 85999.98,
  "campaign_name": "Yaz İndirimleri",
  "promo_code": "SUMMER20",
  "payment_method": "Kredi Kartı",
  "shipping_company": "MNG Kargo",
  "tracking_number": "TR1234567890",
  "device_type": "Mobile",
  "browser": "Chrome Mobile",
  "referrer_source": "Instagram",
  "customer_satisfaction_score": 4.7,
  "session_duration_seconds": 245.5,
  "loyalty_points": 8600,
  ... (ve daha fazlası)
}
```

### Özellikler:
- ✅ **70+ farklı alan** - Hem sayısal hem sözel veriler
- ✅ **Gerçekçi müşteri profilleri** - Faker ile oluşturulmuş
- ✅ **Dinamik fiyatlandırma** - Stok durumuna göre
- ✅ **Kampanya sistemi** - Çeşitli indirimler ve promosyonlar
- ✅ **Lojistik detayları** - Kargo, takip, teslimat bilgileri
- ✅ **Davranış analizi** - Session, device, browser bilgileri
- ✅ **Müşteri segmentasyonu** - VIP, Premium, Regular, New
- ✅ **Tekrar eden müşteriler** - %30 ihtimalle eski müşteriler
- ✅ **Zaman bazlı yoğunluk** - Günün saatine göre sipariş sıklığı

## 🛠️ Servisleri Durdurma

### Otomatik Durdurma

```bash
./stop.sh
```

Bu script consumer process'ini ve Docker servislerini durdurur.

### Manuel Durdurma

```bash
docker-compose down
```

Verileri de silmek için:

```bash
docker-compose down -v
```

## 📝 Notlar

- Producer ve Consumer'ı ayrı terminal pencerelerinde çalıştırın
- Elasticsearch'in hazır olması için birkaç dakika bekleyin
- Kibana'da index pattern oluşturduktan sonra veriler görünmeye başlar
- Dashboard'ları gerçek zamanlı güncellemek için otomatik yenileme ayarlayabilirsiniz

## 🐛 Sorun Giderme

### Kafka bağlantı hatası
- Docker servislerinin çalıştığından emin olun: `docker-compose ps`
- Kafka'nın port 9092'de dinlediğini kontrol edin

### Elasticsearch bağlantı hatası
- Elasticsearch'in hazır olmasını bekleyin: `curl http://localhost:9200`
- Health check: `curl http://localhost:9200/_cluster/health`

### Kibana'da veri görünmüyor
- Index pattern'in doğru oluşturulduğundan emin olun
- Timestamp field'ının seçildiğini kontrol edin
- Producer'ın veri gönderdiğini ve Consumer'ın çalıştığını doğrulayın

## 📚 Teknolojiler

- **Kafka**: Dağıtık veri akışı platformu
- **Elasticsearch**: Arama ve analiz motoru
- **Kibana**: Veri görselleştirme platformu
- **Python**: Veri üretimi ve işleme
- **Docker**: Containerization

## 👨‍💻 Geliştirici

Bu proje, Kafka, Elasticsearch ve Kibana kullanarak gerçek zamanlı veri işleme ve analiz sistemini gösteren bir örnek uygulamadır.
# kafka-elasticsearch-kibbana-projesi-
