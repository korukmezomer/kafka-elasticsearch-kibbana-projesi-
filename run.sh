#!/bin/bash

# Renkli çıktı için
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Kafka-Elasticsearch-Kibana Projesi${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# 1. Docker servislerini başlat
echo -e "${YELLOW}[1/5] Docker servisleri başlatılıyor...${NC}"
docker-compose up -d

if [ $? -ne 0 ]; then
    echo -e "${RED}Docker servisleri başlatılamadı!${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Docker servisleri başlatıldı${NC}"
echo ""

# 2. Servislerin hazır olmasını bekle
echo -e "${YELLOW}[2/5] Servislerin hazır olması bekleniyor...${NC}"

echo "Zookeeper bekleniyor..."
until docker exec zookeeper nc -z localhost 2181 2>/dev/null; do
    sleep 2
done
echo -e "${GREEN}✓ Zookeeper hazır${NC}"

echo "Kafka bekleniyor..."
until docker exec kafka kafka-broker-api-versions --bootstrap-server localhost:9092 2>/dev/null; do
    sleep 2
done
echo -e "${GREEN}✓ Kafka hazır${NC}"

echo "Elasticsearch bekleniyor..."
until curl -s http://localhost:9200/_cluster/health > /dev/null 2>&1; do
    sleep 2
done
echo -e "${GREEN}✓ Elasticsearch hazır${NC}"

echo "Kibana bekleniyor..."
until curl -s http://localhost:5601/api/status > /dev/null 2>&1; do
    sleep 2
done
echo -e "${GREEN}✓ Kibana hazır${NC}"

echo ""

# 3. Python bağımlılıklarını kontrol et ve yükle
echo -e "${YELLOW}[3/5] Python bağımlılıkları kontrol ediliyor...${NC}"

# Venv kontrolü ve aktivasyonu
if [ -d ".venv" ]; then
    echo "Venv bulundu, aktifleştiriliyor..."
    source .venv/bin/activate
    PYTHON_CMD="python3"
    PIP_CMD="pip"
elif [ -d "venv" ]; then
    echo "Venv bulundu, aktifleştiriliyor..."
    source venv/bin/activate
    PYTHON_CMD="python3"
    PIP_CMD="pip"
else
    if ! command -v python3 &> /dev/null; then
        echo -e "${RED}python3 bulunamadı! Lütfen Python 3'ü yükleyin.${NC}"
        exit 1
    fi
    PYTHON_CMD="python3"
    if ! command -v pip3 &> /dev/null; then
        if ! command -v pip &> /dev/null; then
            echo -e "${RED}pip bulunamadı! Lütfen pip'i yükleyin.${NC}"
            exit 1
        else
            PIP_CMD="pip"
        fi
    else
        PIP_CMD="pip3"
    fi
fi

# requirements.txt varsa yükle
if [ -f "requirements.txt" ]; then
    echo "Bağımlılıklar yükleniyor..."
    $PIP_CMD install -q -r requirements.txt
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓ Python bağımlılıkları yüklendi${NC}"
    else
        echo -e "${YELLOW}⚠ Bağımlılık yükleme hatası (devam ediliyor)${NC}"
    fi
else
    echo -e "${YELLOW}⚠ requirements.txt bulunamadı${NC}"
fi

echo ""

# 4. Consumer'ı arka planda başlat
echo -e "${YELLOW}[4/5] Kafka Consumer başlatılıyor...${NC}"

# Önceki consumer process'lerini kontrol et ve kapat
if [ -f "consumer.pid" ]; then
    OLD_PID=$(cat consumer.pid)
    if ps -p $OLD_PID > /dev/null 2>&1; then
        echo "Eski consumer process kapatılıyor..."
        kill $OLD_PID 2>/dev/null
    fi
    rm -f consumer.pid
fi

# Consumer'ı arka planda başlat
rm -f consumer.log
$PYTHON_CMD consumer.py > consumer.log 2>&1 &
CONSUMER_PID=$!
echo $CONSUMER_PID > consumer.pid

# Consumer'ın başlamasını bekle ve log kontrolü yap
echo "Consumer başlatılıyor..."
for i in {1..10}; do
    sleep 1
    if [ -f consumer.log ]; then
        if grep -q "Kafka Consumer başlatıldı\|Veri okuma ve yazma işlemi başladı" consumer.log 2>/dev/null; then
            break
        fi
    fi
done

# Process kontrolü
if ! ps -p $CONSUMER_PID > /dev/null 2>&1; then
    echo -e "${RED}✗ Consumer başlatılamadı!${NC}"
    echo "Log dosyası içeriği:"
    cat consumer.log 2>/dev/null | tail -30
    exit 1
fi

# Log kontrolü - başarılı başlangıç mesajlarını kontrol et
if grep -q "Elasticsearch bağlantısı başarılı\|Kafka Consumer başlatıldı\|Veri okuma ve yazma işlemi başladı" consumer.log 2>/dev/null; then
    echo -e "${GREEN}✓ Consumer başlatıldı (PID: $CONSUMER_PID)${NC}"
    echo "  Log dosyası: consumer.log"
elif grep -q "ERROR.*Elasticsearch\|Traceback\|Exception" consumer.log 2>/dev/null; then
    echo -e "${RED}✗ Consumer'da kritik hata tespit edildi!${NC}"
    echo "Log dosyası içeriği:"
    cat consumer.log 2>/dev/null | tail -30
    kill $CONSUMER_PID 2>/dev/null
    exit 1
else
    # Henüz log'lar yazılmamış olabilir, process çalışıyorsa devam et
    echo -e "${GREEN}✓ Consumer başlatıldı (PID: $CONSUMER_PID)${NC}"
    echo "  Log dosyası: consumer.log"
fi

echo ""

# 5. Producer'ı başlat
echo -e "${YELLOW}[5/5] Kafka Producer başlatılıyor...${NC}"
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Tüm servisler hazır!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${BLUE}Servisler:${NC}"
echo "  • Kafka: localhost:9092"
echo "  • Elasticsearch: http://localhost:9200"
echo "  • Kibana: http://localhost:5601"
echo ""
echo -e "${BLUE}Çalışan process'ler:${NC}"
echo "  • Consumer PID: $CONSUMER_PID (arka planda)"
echo "  • Producer: Bu terminalde çalışacak"
echo ""
echo -e "${YELLOW}Producer başlatılıyor... (Durdurmak için Ctrl+C)${NC}"
echo ""

# Producer'ı ön planda çalıştır
$PYTHON_CMD producer.py

# Producer durduğunda consumer'ı da durdur
echo ""
echo -e "${YELLOW}Producer durduruldu. Consumer kapatılıyor...${NC}"
if [ -f "consumer.pid" ]; then
    CONSUMER_PID=$(cat consumer.pid)
    if ps -p $CONSUMER_PID > /dev/null 2>&1; then
        kill $CONSUMER_PID 2>/dev/null
        echo -e "${GREEN}✓ Consumer kapatıldı${NC}"
    fi
    rm -f consumer.pid
fi

echo ""
echo -e "${BLUE}Script tamamlandı.${NC}"
echo -e "${YELLOW}Docker servislerini durdurmak için: docker-compose down${NC}"
