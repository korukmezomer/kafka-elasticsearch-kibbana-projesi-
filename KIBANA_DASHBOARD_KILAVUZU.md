    # Kibana Dashboard Oluşturma Kılavuzu (Kibana 8.11.0)

    Bu kılavuz, Kibana 8.11.0'da e-ticaret sipariş verileriniz için dashboard oluşturma adımlarını içerir.

    ## 📋 Ön Hazırlık

    ### 1. Kibana'ya Erişim
    Tarayıcınızda şu adrese gidin:
    ```
    http://localhost:5601
    ```

    ### 2. Index Pattern Oluşturma

    Eğer henüz oluşturmadıysanız:

    1. Sol menüden **☰ (hamburger menü)** → **Stack Management** → **Index Patterns** seçin
    2. **Create index pattern** butonuna tıklayın
    3. **Step 1**: Index pattern name: `ecommerce-orders` yazın → **Next step**
    4. **Step 2**: **Time field** dropdown'ından `timestamp` seçin → **Create index pattern**

    ✅ Index pattern hazır!

    ---

    ## 📊 ADIM ADIM DASHBOARD OLUŞTURMA

    ### ADIM 1: Dashboard'a Başlama

    1. Sol menüden **☰ Analytics** → **Dashboards** seçin
    2. Sağ üstteki **Create dashboard** butonuna tıklayın
    3. Açılan ekranda **Create visualization** seçeneğini göreceksiniz

    ---

    ### ADIM 2: İlk Görselleştirmeyi Oluşturma

    #### Görselleştirme 1: Toplam Sipariş Sayısı (Metric)

    1. **Create visualization** butonuna tıklayın
    2. **Visualization type** seçim ekranında **Lens** seçin (Modern ve kolay)
    3. Açılan Lens editöründe:
    - **Data source** olarak `ecommerce-orders` seçin
    - Eğer seçili değilse, üst kısımdan index pattern'i seçin

    4. **Chart type** seçimi:
    - Sol paneldeki görselleştirme ikonlarından **Metric** (sayı ikonu) seçin

    5. **Metric ayarları**:
    - Sol panelde **Primary metric** bölümünde:
        - **Function**: `Count` seçin
        - **Label**: "Toplam Sipariş Sayısı" yazın
        - **Number format**: "Number" seçin (isteğe bağlı)

    6. **Kaydetme**:
    - Sağ üstte **Save and return** butonuna tıklayın
    - **Title**: "Toplam Sipariş Sayısı" yazın
    - **Save** butonuna tıklayın

    ✅ İlk görselleştirme hazır!

    ---

    #### Görselleştirme 2: Toplam Gelir (Metric)

    1. Dashboard'a geri dönün (sol üstteki **← Back to dashboard** veya **Dashboards** menüsü)
    2. **Add** → **Create visualization** → **Lens**
    3. Index: `ecommerce-orders`

    4. **Chart type**: **Metric**

    5. **Metric ayarları**:
    - **Primary metric**:
        - **Function**: `Sum`
        - **Field**: `total_amount`
        - **Label**: "Toplam Gelir (TL)"
        - **Format**: Number → Decimal places: `2`, Suffix: ` TL`

    6. **Save and return** → Title: "Toplam Gelir" → **Save**

    ---

    #### Görselleştirme 3: Kategoriye Göre Sipariş Dağılımı (Pie Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Pie** (pasta grafiği ikonu)

    4. **Pie ayarları**:
    - Sol panelde **Slice by** bölümüne:
        - **Field**: `category.keyword` sürükleyin veya tıklayın
        - **Top values**: `10` (en fazla 10 kategori göster)
    
    - **Size by** bölümüne:
        - **Function**: `Count` seçin

    5. **Renk ayarları** (isteğe bağlı):
    - **Color** sekmesinden renk paletini değiştirebilirsiniz

    6. **Save and return** → Title: "Kategoriye Göre Sipariş Dağılımı" → **Save**

    ---

    #### Görselleştirme 4: En Çok Satılan 10 Ürün (Bar Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Vertical Bar** (dikey çubuk grafik ikonu)

    4. **X-axis (Yatay)**:
    - **Field**: `product_name.keyword` sürükleyin
    - **Top values**: `10` seçin
    - **Sort**: `Value (desc)` (Değere göre azalan)

    5. **Y-axis (Dikey)**:
    - Otomatik olarak **Count** seçilir
    - Label: "Sipariş Sayısı"

    6. **Save and return** → Title: "En Çok Satılan 10 Ürün" → **Save**

    ---

    #### Görselleştirme 5: Zaman İçinde Sipariş Trendi (Line Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Line** (çizgi grafik ikonu)

    4. **X-axis (Zaman)**:
    - **Field**: `timestamp` sürükleyin
    - **Interval**: `1 minute` veya `5 minutes` seçin (ihtiyacınıza göre)
    - **Date format**: Otomatik

    5. **Y-axis (Değer)**:
    - **Function**: `Count`
    - **Label**: "Sipariş Sayısı"

    6. **Save and return** → Title: "Zaman İçinde Sipariş Trendi" → **Save**

    ---

    #### Görselleştirme 6: Şehirlere Göre Sipariş Dağılımı (Bar Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Vertical Bar**

    4. **X-axis**:
    - **Field**: `customer_city.keyword`
    - **Top values**: `10`
    - **Sort**: `Value (desc)`

    5. **Y-axis**: **Count**

    6. **Save and return** → Title: "Şehirlere Göre Sipariş Dağılımı" → **Save**

    ---

    #### Görselleştirme 7: Ortalama Sipariş Tutarı (Metric)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Metric**

    4. **Primary metric**:
    - **Function**: `Average`
    - **Field**: `total_amount`
    - **Label**: "Ortalama Sipariş Tutarı"
    - **Format**: Number → Decimal places: `2`, Suffix: ` TL`

    5. **Save and return** → Title: "Ortalama Sipariş Tutarı" → **Save**

    ---

    #### Görselleştirme 8: Ödeme Yöntemlerine Göre Dağılım (Pie Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Pie**

    4. **Slice by**: `payment_method.keyword`
    5. **Size by**: `Count`

    6. **Save and return** → Title: "Ödeme Yöntemleri Dağılımı" → **Save**

    ---

    #### Görselleştirme 9: Müşteri Segmentlerine Göre Gelir (Bar Chart)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Vertical Bar**

    4. **X-axis**: `customer_segment.keyword`
    5. **Y-axis**: 
    - **Function**: `Sum`
    - **Field**: `total_amount`
    - **Label**: "Toplam Gelir (TL)"
    - **Format**: Number → Decimal places: `2`, Suffix: ` TL`

    6. **Save and return** → Title: "Müşteri Segmentlerine Göre Gelir" → **Save**

    ---

    #### Görselleştirme 10: Ürün Markalarına Göre Sipariş (Horizontal Bar)

    1. Dashboard'a dönün → **Add** → **Create visualization** → **Lens**
    2. Index: `ecommerce-orders`

    3. **Chart type**: **Horizontal Bar** (yatay çubuk ikonu)

    4. **Y-axis**: `brand.keyword`
    5. **X-axis**: `Count`

    6. **Save and return** → Title: "Markalara Göre Sipariş Dağılımı" → **Save**

    ---

    ### ADIM 3: Dashboard'u Düzenleme ve Yerleştirme

    Artık tüm görselleştirmeleri oluşturdunuz! Dashboard'a dönün:

    1. **Dashboards** menüsünden oluşturduğunuz dashboard'u açın
    2. **Edit** butonuna tıklayın

    #### Görselleştirmeleri Ekleme:

    1. **Add** → **Existing** seçin
    2. Oluşturduğunuz görselleştirmeleri seçerek ekleyin:
    - ✅ Toplam Sipariş Sayısı
    - ✅ Toplam Gelir
    - ✅ Ortalama Sipariş Tutarı
    - ✅ Kategoriye Göre Sipariş Dağılımı
    - ✅ En Çok Satılan 10 Ürün
    - ✅ Zaman İçinde Sipariş Trendi
    - ✅ Şehirlere Göre Sipariş Dağılımı
    - ✅ Ödeme Yöntemleri Dağılımı
    - ✅ Müşteri Segmentlerine Göre Gelir
    - ✅ Markalara Göre Sipariş Dağılımı

    3. **Save** butonuna tıklayın

    #### Görselleştirmeleri Yeniden Boyutlandırma:

    1. Her görselleştirmenin sağ alt köşesinde **drag handle** (köşe çizgisi) var
    2. Sürükleyerek boyutunu değiştirebilirsiniz
    3. Görselleştirmeleri sürükleyerek konumlarını değiştirebilirsiniz

    **Önerilen Yerleşim:**
    - **Üst satır**: Metrikler (Toplam Sipariş, Toplam Gelir, Ortalama Tutar) - 3 küçük kutu
    - **İkinci satır**: Zaman İçinde Trend (geniş)
    - **Üçüncü satır**: Kategoriler (sol) + Ödeme Yöntemleri (sağ)
    - **Dördüncü satır**: En Çok Satılan Ürünler (geniş)
    - **Alt satırlar**: Diğer görselleştirmeler

    ---

    ### ADIM 4: Dashboard'u Kaydetme

    1. Sağ üstte **Save** butonuna tıklayın
    2. **Title**: "E-ticaret Sipariş Dashboard" yazın
    3. **Description**: (isteğe bağlı) "Gerçek zamanlı e-ticaret sipariş analizleri"
    4. **Save** butonuna tıklayın

    ✅ Dashboard hazır!

    ---

    ### ADIM 5: Gerçek Zamanlı Güncelleme (Auto-refresh)

    Dashboard'u gerçek zamanlı yapmak için:

    1. Dashboard'u açın (view mode'da)
    2. Sağ üstteki **Auto-refresh** butonuna tıklayın (🔄 ikonu)
    3. Yenileme sıklığını seçin:
    - **10 seconds** (önerilen)
    - **30 seconds**
    - **1 minute**
    - Veya özel aralık

    4. **Start** butonuna tıklayın

    ✅ Dashboard artık otomatik güncellenecek!

    ---

    ### ADIM 6: Zaman Filtresi Ayarlama

    1. Dashboard'un sağ üstündeki **time picker** (saat ikonu) tıklayın
    2. Varsayılan zaman aralığını seçin:
    - **Last 1 hour** (gerçek zamanlı için)
    - **Last 15 minutes**
    - **Last 24 hours**
    - Veya **Absolute** (belirli tarih aralığı)

    3. **Save** butonuna tıklayın

    Bu ayar dashboard'un varsayılan zaman aralığını belirler.

    ---

    ## 🎨 İleri Seviye Özellikler

    ### Filtreler Ekleme

    1. Dashboard edit mode'dayken, üst kısımdan **Add filter** butonuna tıklayın
    2. Örnek filtreler:
    - `customer_segment: VIP` (sadece VIP müşteriler)
    - `category: Elektronik` (sadece elektronik ürünler)
    - `total_amount: >50000` (50000 TL üzeri siparişler)

    ### Kontrol Panel (Controls) Ekleme

    1. **Add** → **Control** seçin
    2. **Options List** seçin
    3. **Field**: `customer_segment.keyword` seçin
    4. **Title**: "Müşteri Segmenti"
    5. **Save and return**

    Artık dashboard'ta dropdown ile filtreleme yapabilirsiniz!

    ### KPI Görselleştirmeleri (Toplam Gelir + Değişim Yüzdesi)

    1. **Lens** ile yeni görselleştirme oluşturun
    2. **Metric** seçin
    3. **Primary metric**:
    - **Function**: `Sum`
    - **Field**: `total_amount`
    4. **Secondary metric** ekleyin:
    - **Function**: `Sum`
    - **Field**: `total_amount`
    - **Time shift**: `previous period` seçin
    5. Böylece mevcut dönem vs önceki dönem karşılaştırması yapabilirsiniz

    ---

    ## 📸 Dashboard Önizleme İpuçları

    ### Responsive Tasarım
    - Dashboard'u farklı ekran boyutlarında test edin
    - Görselleştirmeleri yeniden boyutlandırarak mobil uyumlu hale getirin

    ### Renk Şemaları
    - Her görselleştirmede **Color** sekmesinden renk paletini özelleştirebilirsiniz
    - Tutarlı bir renk şeması kullanın (ör: mavi tonları)

    ### Başlıklar ve Açıklamalar
    - Görselleştirmelere açıklayıcı başlıklar ekleyin
    - Gerekirse **Panel title** altında açıklama metni ekleyin

    ---

    ## 🔍 Hızlı Kontrol Listesi

    Dashboard oluştururken kontrol edin:

    - [ ] Index pattern oluşturuldu mu? (`ecommerce-orders`)
    - [ ] Time field ayarlandı mı? (`timestamp`)
    - [ ] Tüm görselleştirmeler eklendi mi?
    - [ ] Görselleştirmeler düzenli yerleştirildi mi?
    - [ ] Dashboard kaydedildi mi?
    - [ ] Auto-refresh açıldı mı?
    - [ ] Zaman filtresi ayarlandı mı?
    - [ ] Veriler görünüyor mu? (Discover'da kontrol edin)

    ---

    ## 🐛 Sorun Giderme

    **Veri görünmüyor?**
    1. Discover'da veri olup olmadığını kontrol edin
    2. Zaman filtresini genişletin
    3. Index pattern'in doğru seçildiğinden emin olun

    **Görselleştirme hatası?**
    1. Field adlarının doğru olduğundan emin olun (`.keyword` eklemeyi unutmayın)
    2. Veri tipinin doğru olduğunu kontrol edin
    3. Zaman aralığında veri olup olmadığını kontrol edin

    **Dashboard yavaş yükleniyor?**
    1. Zaman aralığını daraltın
    2. Görselleştirmelerdeki veri sayısını sınırlayın (Top values)
    3. Auto-refresh süresini artırın

    ---

    ## ✅ Tamamlandı!

    Artık profesyonel bir dashboard'unuz var! 

    **Dashboard URL'iniz:**
    ```
    http://localhost:5601/app/dashboards#/view/[dashboard-id]
    ```

    Dashboard'u paylaşmak için:
    1. Dashboard'u açın
    2. **Share** → **Permalink** veya **PDF report** seçeneklerini kullanın

    **İyi analizler! 📊**
