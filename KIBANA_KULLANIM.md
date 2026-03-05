# Kibana Kullanım Kılavuzu

Bu kılavuz, Kibana'da e-ticaret sipariş verilerinizi görselleştirmek için adım adım talimatlar içerir.

## 1. Kibana'ya Erişim

Tarayıcınızda şu adrese gidin:
```
http://localhost:5601
```

Kibana açıldığında hoş geldiniz ekranını göreceksiniz.

## 2. Index Pattern Oluşturma

### Adım 1: Stack Management'a Git
1. Sol menüden **☰ (hamburger menü)** tıklayın
2. **Stack Management** seçin
3. **Index Patterns** seçin

### Adım 2: Index Pattern Oluştur
1. **Create index pattern** butonuna tıklayın
2. **Step 1 of 2: Define index pattern**
   - Index pattern name: `ecommerce-orders` yazın
   - **Next step** butonuna tıklayın

3. **Step 2 of 2: Configure settings**
   - **Time field** dropdown'ından `timestamp` seçin
   - **Create index pattern** butonuna tıklayın

✅ Index pattern başarıyla oluşturuldu!

## 3. Verileri Keşfetme (Discover)

1. Sol menüden **Discover** seçin
2. Üst kısımdan index pattern olarak `ecommerce-orders` seçin
3. Sağ üstteki zaman aralığını seçin (ör: "Last 15 minutes" veya "Last 1 hour")
4. Gelen sipariş verilerini tablo halinde görebilirsiniz
5. Herhangi bir kayda tıklayarak detayları görebilirsiniz

## 4. Görselleştirmeler Oluşturma

### Görselleştirme 1: Toplam Sipariş Sayısı (Metric)

1. Sol menüden **Visualize Library** seçin (veya **Analytics > Visualize Library**)
2. **Create visualization** butonuna tıklayın
3. **Lens** seçin
4. Index pattern olarak `ecommerce-orders` seçin
5. **Metric** tipini seçin
6. Sağ panelde **Primary metric** altında:
   - **Aggregation**: Count
   - **Label**: "Toplam Sipariş Sayısı"
7. **Save** butonuna tıklayın
8. **Name**: "Toplam Sipariş Sayısı" yazın ve kaydedin

### Görselleştirme 2: Toplam Gelir (Metric)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Metric** tipi
4. **Primary metric**:
   - **Aggregation**: Sum
   - **Field**: `total_amount`
   - **Label**: "Toplam Gelir (TL)"
5. **Format**: Number > Decimal places: 2, Suffix: " TL"
6. **Save** → Name: "Toplam Gelir"

### Görselleştirme 3: Kategoriye Göre Sipariş Dağılımı (Pie Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Pie** tipini seçin
4. **Slice by** bölümüne `category.keyword` field'ını sürükleyin
5. **Size by** için **Count** seçin
6. **Save** → Name: "Kategoriye Göre Sipariş Dağılımı"

### Görselleştirme 4: En Çok Satılan Ürünler (Bar Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Vertical Bar** tipini seçin
4. **X-axis**: `product_name.keyword` field'ını sürükleyin
5. **Y-axis**: **Count** (otomatik)
6. X-axis ayarlarında:
   - **Top values**: 10
   - **Sort**: Value descending
7. **Save** → Name: "En Çok Satılan 10 Ürün"

### Görselleştirme 5: Şehirlere Göre Sipariş Dağılımı (Bar Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Vertical Bar** tipi
4. **X-axis**: `customer_city.keyword`
5. **Y-axis**: **Count**
6. **Sort**: Value descending
7. **Save** → Name: "Şehirlere Göre Sipariş Dağılımı"

### Görselleştirme 6: Zaman İçinde Sipariş Trendi (Line Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Line** tipini seçin
4. **X-axis**: `timestamp` field'ını sürükleyin
   - **Interval**: 1 minute (veya ihtiyacınıza göre)
5. **Y-axis**: **Count**
6. **Save** → Name: "Zaman İçinde Sipariş Trendi"

### Görselleştirme 7: Ödeme Yöntemlerine Göre Dağılım (Pie Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Pie** tipi
4. **Slice by**: `payment_method.keyword`
5. **Size by**: **Count**
6. **Save** → Name: "Ödeme Yöntemleri"

### Görselleştirme 8: Ortalama Sipariş Tutarı (Metric)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Metric** tipi
4. **Primary metric**:
   - **Aggregation**: Average
   - **Field**: `total_amount`
   - **Label**: "Ortalama Sipariş Tutarı"
5. **Format**: Number > Decimal places: 2, Suffix: " TL"
6. **Save** → Name: "Ortalama Sipariş Tutarı"

### Görselleştirme 9: Kargo Firmalarına Göre Dağılım (Bar Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Vertical Bar** tipi
4. **X-axis**: `shipping_company.keyword`
5. **Y-axis**: **Count**
6. **Save** → Name: "Kargo Firmaları Dağılımı"

### Görselleştirme 10: Sipariş Durumları (Pie Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Pie** tipi
4. **Slice by**: `order_status.keyword`
5. **Size by**: **Count**
6. **Save** → Name: "Sipariş Durumları"

### Görselleştirme 11: Kategorilere Göre Toplam Gelir (Bar Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Vertical Bar** tipi
4. **X-axis**: `category.keyword`
5. **Y-axis**:
   - **Aggregation**: Sum
   - **Field**: `total_amount`
   - **Label**: "Toplam Gelir (TL)"
6. **Format**: Number > Decimal places: 2, Suffix: " TL"
7. **Save** → Name: "Kategorilere Göre Toplam Gelir"

### Görselleştirme 12: Saatlik Sipariş Dağılımı (Bar Chart)

1. **Create visualization** > **Lens**
2. Index: `ecommerce-orders`
3. **Vertical Bar** tipi
4. **X-axis**: `timestamp`
   - **Interval**: 1 hour
5. **Y-axis**: **Count**
6. **Save** → Name: "Saatlik Sipariş Dağılımı"

## 5. Dashboard Oluşturma

1. Sol menüden **Dashboards** seçin
2. **Create dashboard** butonuna tıklayın
3. **Add panels** veya **Add** butonuna tıklayın
4. Oluşturduğunuz görselleştirmeleri seçerek dashboard'a ekleyin:
   - "Toplam Sipariş Sayısı"
   - "Toplam Gelir"
   - "Ortalama Sipariş Tutarı"
   - "Kategoriye Göre Sipariş Dağılımı"
   - "En Çok Satılan 10 Ürün"
   - "Şehirlere Göre Sipariş Dağılımı"
   - "Zaman İçinde Sipariş Trendi"
   - "Ödeme Yöntemleri"
   - "Kargo Firmaları Dağılımı"
   - "Sipariş Durumları"
   - "Kategorilere Göre Toplam Gelir"
   - "Saatlik Sipariş Dağılımı"

5. Görselleştirmeleri istediğiniz gibi yerleştirin ve boyutlandırın
6. Sağ üstten **Save** butonuna tıklayın
7. **Name**: "E-ticaret Sipariş Dashboard" yazın
8. **Save** butonuna tıklayın

## 6. Dashboard'u Gerçek Zamanlı Yapma

1. Dashboard'u açın
2. Sağ üstteki zaman filtresini seçin (ör: "Last 1 hour")
3. **Auto-refresh** butonuna tıklayın (saat ikonu)
4. Yenileme sıklığını seçin (ör: 10 seconds)
5. Dashboard artık otomatik olarak güncellenecek!

## 7. Özel Analizler (Elasticsearch Query ile)

### En Çok Sipariş Verilen Ürünler
Discover'da aşağıdaki sorguyu kullanabilirsiniz:
```
{
  "aggs": {
    "top_products": {
      "terms": {
        "field": "product_name.keyword",
        "size": 10,
        "order": { "_count": "desc" }
      }
    }
  }
}
```

### Belirli Bir Şehirdeki Siparişler
Filter ekleyin: `customer_city.keyword: "İstanbul"`

### Yüksek Tutarlı Siparişler
Filter: `total_amount: >50000`

## 8. İpuçları ve Püf Noktaları

- **Zaman Aralığı**: Dashboard'ları gösterirken zaman aralığını doğru seçtiğinizden emin olun
- **Auto-refresh**: Gerçek zamanlı görüntüleme için auto-refresh'i açın
- **Field Types**: `.keyword` field'ları kategori ve metin aramaları için kullanın
- **Formatting**: Metrik görselleştirmelerinde sayı formatlarını özelleştirin (TL, virgül, vs.)
- **Colors**: Görselleştirmelerin renklerini özelleştirerek daha iyi bir görünüm elde edebilirsiniz

## 9. Hızlı Başlangıç (Özet)

1. ✅ Kibana'ya girin: http://localhost:5601
2. ✅ Index pattern oluşturun: `ecommerce-orders` (time field: `timestamp`)
3. ✅ Discover'da verileri kontrol edin
4. ✅ Lens ile görselleştirmeler oluşturun
5. ✅ Dashboard'a görselleştirmeleri ekleyin
6. ✅ Auto-refresh'i açın ve gerçek zamanlı takip edin!

## Sorun Giderme

**Veri görünmüyor?**
- Producer'ın çalıştığından emin olun
- Consumer'ın çalıştığını kontrol edin (`consumer.log`)
- Zaman aralığını genişletin
- Index pattern'in doğru oluşturulduğunu kontrol edin

**Görselleştirme hatası?**
- Field adlarının doğru olduğundan emin olun (`.keyword` eklemeyi unutmayın)
- Veri tipinin doğru olduğunu kontrol edin
- Index'te veri olup olmadığını Discover'da kontrol edin

**Performance sorunları?**
- Çok fazla veri varsa zaman aralığını daraltın
- Görselleştirmelerde `size` parametresini sınırlayın
- Elasticsearch cluster health'ini kontrol edin: http://localhost:9200/_cluster/health
