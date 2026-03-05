#!/bin/bash

# Renkli çıktı için
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Servisler durduruluyor...${NC}"
echo ""

# Consumer process'ini durdur
if [ -f "consumer.pid" ]; then
    CONSUMER_PID=$(cat consumer.pid)
    if ps -p $CONSUMER_PID > /dev/null 2>&1; then
        echo -e "${YELLOW}Consumer durduruluyor (PID: $CONSUMER_PID)...${NC}"
        kill $CONSUMER_PID 2>/dev/null
        sleep 1
        echo -e "${GREEN}✓ Consumer durduruldu${NC}"
    fi
    rm -f consumer.pid
fi

# Docker servislerini durdur
echo -e "${YELLOW}Docker servisleri durduruluyor...${NC}"
docker-compose down

echo ""
echo -e "${GREEN}✓ Tüm servisler durduruldu${NC}"
