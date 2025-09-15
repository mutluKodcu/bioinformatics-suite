# Bioinformatics Suite - Akış (Flow) Diagramı

Bu belge, **bioinformatics-suite** uygulamasının kullanıcıdan veri girişine kadar olan akışını ve analiz sürecini anlatır.

---

## Temel Akış Adımları

1. **Kullanıcı Girişi (Login)**
   - Web UI (React) → AuthController
   - Backend → JWT Token üretir
   - Token frontend’de saklanır

2. **Analiz Başlatma**
   - Kullanıcı dosya yükler (FASTA, VCF, Protein)
   - Seçilen analiz türüne göre uygun modül çalışır:
     - DNA → `dna-sequence-analyzer`, `dna-analyzer-java`, `gc-visualizer-java`
     - Protein → `protein-analyzer-web`, `protein-aligner-java`
     - VCF → `vcf-analyzer-java`
   - Backend → `Sequence` ve `Analysis` entity oluşturur
   - Kafka → analiz job’ı microservice’e gönderir

3. **Analiz İşleme**
   - Java modülleri / Python microservice:
     - DNA: motif, ORF, GC hesaplama
     - Protein: amino asit dağılımı
     - Grafik oluşturma (JavaFX veya Python Matplotlib)
   - Sonuç JSON/PDF/PNG olarak backend’e geri gönderilir

4. **Sonuç Gösterimi**
   - Backend → REST API üzerinden frontend’e gönderir
   - React → Bar chart, Pie chart veya tablo ile gösterir
   - Analiz geçmişi → PostgreSQL’de saklanır
   - Kullanıcı geçmişi dashboard’dan görüntüler

---

## Açıklamalar

Kullanıcı login olduktan sonra dashboard’a yönlendirilir ve JWT token ile kimlik doğrulama sağlanır.

Dosya yükleme işleminden sonra backend, ilgili modüle job gönderir. Kafka, bu job’ların kuyruğa alınmasını sağlar.

Modüller, gelen veriyi analiz eder ve grafik/rapor üretir:

DNA analiz modülleri: motif, ORF, GC yüzdesi

Protein analiz modülleri: amino asit dağılımı, hizalama

VCF analiz modülleri: varyant analizi

Sonuçlar frontend’e iletilir ve kullanıcıya görselleştirilir (Chart.js veya JavaFX)

Analizler PostgreSQL veritabanında saklanır, kullanıcı geçmişi görüntülenebilir

Python microservice (matplotlib) ile grafikler backend’den alınıp frontend/JavaFX’e sunulabilir
