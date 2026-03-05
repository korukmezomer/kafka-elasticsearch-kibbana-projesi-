#!/usr/bin/env python3
"""
Kafka Consumer - Elasticsearch Writer
Kafka'dan sipariş verilerini okur ve Elasticsearch'e yazar.
"""

import json
import logging
from datetime import datetime
from kafka import KafkaConsumer
from kafka.errors import KafkaError
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import time

# Logging ayarları
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class KafkaElasticsearchConnector:
    """Kafka'dan veri okuyup Elasticsearch'e yazan sınıf."""
    
    def __init__(self, kafka_servers, kafka_topic, es_host, es_index):
        self.kafka_servers = kafka_servers
        self.kafka_topic = kafka_topic
        self.es_host = es_host
        self.es_index = es_index
        
        # Kafka Consumer oluştur
        self.consumer = KafkaConsumer(
            kafka_topic,
            bootstrap_servers=kafka_servers,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            key_deserializer=lambda k: k.decode('utf-8') if k else None,
            auto_offset_reset='earliest',  # En eski mesajdan başla
            enable_auto_commit=True,
            group_id='elasticsearch-consumer-group',
            consumer_timeout_ms=1000  # 1 saniye timeout
        )
        
        # Elasticsearch client oluştur (8.x için)
        self.es = Elasticsearch(
            [es_host],
            verify_certs=False,
            ssl_show_warn=False
        )
        
        # Elasticsearch index'ini oluştur
        self.create_index()
        
    def create_index(self):
        """Elasticsearch index'ini ve mapping'ini oluşturur."""
        if not self.es.indices.exists(index=self.es_index):
            mapping = {
                "mappings": {
                    "properties": {
                        # Temel sipariş bilgileri
                        "order_id": {"type": "keyword"},
                        "order_uuid": {"type": "keyword"},
                        "timestamp": {"type": "date"},
                        "order_date": {"type": "keyword"},
                        "order_time": {"type": "keyword"},
                        "order_day_of_week": {"type": "keyword"},
                        "order_month": {"type": "keyword"},
                        "order_quarter": {"type": "keyword"},
                        "order_status": {"type": "keyword"},
                        "order_priority": {"type": "keyword"},
                        "order_notes": {"type": "text"},
                        "special_instructions": {"type": "text"},
                        
                        # Müşteri bilgileri
                        "customer_id": {"type": "integer"},
                        "customer_name": {"type": "text", "fields": {"keyword": {"type": "keyword"}}},
                        "customer_email": {"type": "keyword"},
                        "customer_phone": {"type": "keyword"},
                        "customer_age": {"type": "integer"},
                        "customer_gender": {"type": "keyword"},
                        "customer_city": {"type": "keyword"},
                        "customer_region": {"type": "keyword"},
                        "customer_postal_code": {"type": "keyword"},
                        "customer_address": {"type": "text"},
                        "customer_segment": {"type": "keyword"},
                        "registration_date": {"type": "date"},
                        "total_orders": {"type": "integer"},
                        "is_returning_customer": {"type": "boolean"},
                        "loyalty_points": {"type": "integer"},
                        "customer_feedback": {"type": "text"},
                        "customer_satisfaction_score": {"type": "float"},
                        
                        # Ürün bilgileri
                        "product_id": {"type": "integer"},
                        "product_name": {"type": "text", "fields": {"keyword": {"type": "keyword"}}},
                        "product_sku": {"type": "keyword"},
                        "category": {"type": "keyword"},
                        "subcategory": {"type": "keyword"},
                        "brand": {"type": "keyword"},
                        "product_rating": {"type": "float"},
                        "product_reviews_count": {"type": "integer"},
                        "stock_quantity": {"type": "integer"},
                        "unit_price": {"type": "float"},
                        "manufacturer": {"type": "keyword"},
                        "warranty_period_months": {"type": "integer"},
                        "product_color": {"type": "keyword"},
                        "product_size": {"type": "keyword"},
                        
                        # Sipariş detayları (sayısal)
                        "quantity": {"type": "integer"},
                        "subtotal": {"type": "float"},
                        "segment_discount": {"type": "float"},
                        "campaign_discount": {"type": "float"},
                        "campaign_name": {"type": "keyword"},
                        "promo_code": {"type": "keyword"},
                        "promo_discount": {"type": "float"},
                        "total_discount": {"type": "float"},
                        "discount_percentage": {"type": "float"},
                        "shipping_cost": {"type": "float"},
                        "shipping_type": {"type": "keyword"},
                        "tax_rate": {"type": "float"},
                        "tax_amount": {"type": "float"},
                        "total_amount": {"type": "float"},
                        "profit_margin_percentage": {"type": "float"},
                        
                        # Ödeme bilgileri
                        "payment_method": {"type": "keyword"},
                        "payment_fee": {"type": "float"},
                        "payment_processing_time_hours": {"type": "integer"},
                        "payment_status": {"type": "keyword"},
                        "transaction_id": {"type": "keyword"},
                        "payment_provider": {"type": "keyword"},
                        
                        # Lojistik bilgileri
                        "shipping_company": {"type": "keyword"},
                        "tracking_number": {"type": "keyword"},
                        "estimated_delivery_date": {"type": "date"},
                        "shipping_status": {"type": "keyword"},
                        "delivery_address": {"type": "text"},
                        "delivery_notes": {"type": "text"},
                        "requires_signature": {"type": "boolean"},
                        
                        # Davranış verileri (sayısal ve sözel)
                        "session_duration_seconds": {"type": "float"},
                        "pages_viewed": {"type": "integer"},
                        "cart_abandonment_rate": {"type": "float"},
                        "clicked_ads_count": {"type": "integer"},
                        "time_to_purchase_minutes": {"type": "float"},
                        "referrer_source": {"type": "keyword"},
                        "device_type": {"type": "keyword"},
                        "browser": {"type": "keyword"},
                        "operating_system": {"type": "keyword"},
                        "ip_address": {"type": "ip"},
                        "user_agent": {"type": "text"},
                        "language": {"type": "keyword"},
                        "promotion_channel": {"type": "keyword"},
                        
                        # Ekstra metrikler
                        "return_probability": {"type": "float"},
                        "upsell_opportunity_score": {"type": "float"},
                        "recommendation_score": {"type": "float"},
                        
                        # Session bilgileri
                        "session_id": {"type": "keyword"},
                        "request_id": {"type": "keyword"},
                    }
                }
            }
            
            # Elasticsearch 8.x+ için mappings parametresi kullanılıyor
            try:
                # Yeni API (8.x+)
                self.es.indices.create(index=self.es_index, mappings=mapping['mappings'])
            except (TypeError, KeyError):
                # Eski API desteği (7.x)
                self.es.indices.create(index=self.es_index, body=mapping)
            logger.info(f"Elasticsearch index oluşturuldu: {self.es_index}")
        else:
            logger.info(f"Elasticsearch index zaten mevcut: {self.es_index}")
    
    def process_message(self, message):
        """Kafka mesajını işler ve Elasticsearch'e yazar."""
        try:
            order_data = message.value
            order_id = order_data.get('order_id')
            
            # Elasticsearch document ID olarak order_id kullan
            doc_id = order_id
            
            # Elasticsearch'e yaz
            response = self.es.index(
                index=self.es_index,
                id=doc_id,
                document=order_data
            )
            
            logger.info(
                f"Elasticsearch'e yazıldı: {order_id} - "
                f"{order_data.get('product_name')} - "
                f"{order_data.get('total_amount')} TL - "
                f"Result: {response['result']}"
            )
            
            return True
            
        except Exception as e:
            logger.error(f"Mesaj işleme hatası: {e}")
            logger.error(f"Mesaj içeriği: {message.value if message else 'None'}")
            return False
    
    def start_consuming(self):
        """Kafka'dan sürekli veri okur ve Elasticsearch'e yazar."""
        logger.info(f"Kafka Consumer başlatıldı. Topic: {self.kafka_topic}")
        logger.info(f"Elasticsearch: {self.es_host}, Index: {self.es_index}")
        logger.info("Veri okuma ve yazma işlemi başladı...")
        
        processed_count = 0
        
        try:
            while True:
                # Kafka'dan mesaj al
                message_pack = self.consumer.poll(timeout_ms=1000)
                
                if not message_pack:
                    # Mesaj yoksa kısa bir süre bekle
                    time.sleep(0.1)
                    continue
                
                # Her partition için mesajları işle
                for topic_partition, messages in message_pack.items():
                    for message in messages:
                        if self.process_message(message):
                            processed_count += 1
                            
                            # Her 10 mesajda bir özet log
                            if processed_count % 10 == 0:
                                logger.info(f"Toplam işlenen mesaj sayısı: {processed_count}")
                
        except KeyboardInterrupt:
            logger.info("\nConsumer durduruluyor...")
        except Exception as e:
            logger.error(f"Beklenmeyen hata: {e}")
        finally:
            self.consumer.close()
            logger.info(f"Consumer kapatıldı. Toplam işlenen mesaj: {processed_count}")


def main():
    """Ana fonksiyon."""
    # Yapılandırma
    KAFKA_SERVERS = ['localhost:9092']
    KAFKA_TOPIC = 'ecommerce-orders'
    ES_HOST = 'http://localhost:9200'
    ES_INDEX = 'ecommerce-orders'
    
    # Elasticsearch bağlantısını kontrol et
    es = Elasticsearch(
        [ES_HOST],
        verify_certs=False,
        ssl_show_warn=False
    )
    try:
        # Elasticsearch 8.x+ için cluster info ile bağlantıyı test et
        cluster_info = es.info()
        logger.info(f"Elasticsearch bağlantısı başarılı! Cluster: {cluster_info.get('cluster_name', 'unknown')}")
    except Exception as e:
        logger.error(f"Elasticsearch bağlantı hatası: {e}")
        logger.error("Lütfen Elasticsearch'in çalıştığından ve erişilebilir olduğundan emin olun.")
        return
    
    # Connector oluştur ve başlat
    connector = KafkaElasticsearchConnector(
        kafka_servers=KAFKA_SERVERS,
        kafka_topic=KAFKA_TOPIC,
        es_host=ES_HOST,
        es_index=ES_INDEX
    )
    
    connector.start_consuming()


if __name__ == "__main__":
    main()
