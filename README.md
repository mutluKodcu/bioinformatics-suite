
# Bioinformatics-Suite

## Proje Adı : `bioinformatics-suite`
**Bioinformatics Suite** — Genomik ve Protein Analizi

## Amaç 

DNA / protein analizleri, motif/ORF arama, BLAST otomasyonu, görselleştirme ve analiz geçmişini destekleyen tam özellikli bir örnek uygulamadır.

---

## Kullanılacak Teknolojiler
- Java 17, Spring Boot (Layered Architecture)
- Spring Data JPA
- PostgreSQL
- Spring Security (JWT, Role-based)
- Apache Kafka
- Docker & docker-compose
- Swagger (OpenAPI)
- ReactJS + Chart.js
- JavaFX (Desktop Visualization)
- Python (Matplotlib microservice)
- REST API

---
## Proje Klasör Yapısı (Güncel)

```
bioinformatics-suite/
├── README.md
├── LICENSE
├── .gitignore
├── docs/
├── infra/
│ └── ...
├── modules/
│ ├── dna-sequence-analyzer/
│ ├── dna-analyzer-java/
│ ├── gc-visualizer-java/
│ ├── motif-finder-java/
│ ├── orf-finder-java/
│ ├── protein-analyzer-web/
│ ├── protein-aligner-java/
│ ├── protein-analyzer-history/
│ └── vcf-analyzer-java/
├── backend/
│ ├── pom.xml
│ ├── Dockerfile
│ └── src/
│ ├── main/
│ │ ├── java/com/bioinformatics/suite/
│ │ │ ├── BioinformaticsSuiteApplication.java
│ │ │ ├── domain/
│ │ │ │ ├── User.java
│ │ │ │ ├── Analysis.java
│ │ │ │ ├── Sequence.java
│ │ │ │ └── BlastResult.java
│ │ │ ├── repositories/
│ │ │ │ ├── UserRepository.java
│ │ │ │ ├── AnalysisRepository.java
│ │ │ │ └── SequenceRepository.java
│ │ │ ├── services/
│ │ │ │ ├── UserService.java
│ │ │ │ └── AnalysisService.java
│ │ │ ├── controllers/
│ │ │ │ ├── AuthController.java
│ │ │ │ └── AnalysisController.java
│ │ │ ├── security/
│ │ │ │ ├── WebSecurityConfig.java
│ │ │ │ ├── JwtUtil.java
│ │ │ │ ├── JwtFilter.java
│ │ │ │ └── CustomUserDetailsService.java
│ │ │ └── kafka/
│ │ │ ├── KafkaConfig.java
│ │ │ ├── SequenceProducer.java
│ │ │ └── SequenceConsumer.java
│ └── resources/
│ ├── application.yml
│ └── logback-spring.xml
├── frontend/
│ ├── package.json
│ ├── vite.config.js
│ └── src/
├── javafx-visualizer/
├── python-visualizer-service/
├── docker-compose.yml
└── scripts/
```
---
 # Modüler Bilgiler
 
 ### dna-sequence-analyzer - Genomik Veri Analizi ve Görselleştirme 
 * Genom dizilerini (DNA) analiz etmek
 * GC oranı, baz frekansı, sekans uzunluğu gibi temel metrikleri çıkarmak
 * Görselleştirerek anlamlı hale getirmek

	- FASTA dosyasından çoklu diziler okuma
	- Baz oranı, GC yüzdesi hesaplama ve GC içeriğini % olarak çıkar
	- Görselleştirme ile frekans karşılaştırma
	- Her sekansın uzunluğunu bul
	- A, T, C, G oranlarını hesapla
	- Sonuçları bir DataFrame içinde tut
	- Sonuçları sütun grafiği ile görselleştir

BLAST Otomasyonu ve Genetik Benzerlik Karşılaştırması
* Bir DNA veya protein dizisini BLAST (Basic Local Alignment Search Tool) ile karşılaştırmak
* Sekans Benzerlik Karşılaştırması (NCBI)

	- BLAST API kullanımı
	- BLAST çıktısını işlemek
		* BLAST API ile Otomasyon Akışı:
			- Kullanıcıdan FASTA sekansı alınır
			- NCBI BLAST API’ye gönderilir
			- Sonuçlar XML formatında indirilir
				* XML Parser (ElementTree)
			- En iyi eşleşen sekanslar ve E-value değerleri filtrelenir

### dna-analyzer-java - DNA Baz Frekans Analizörü Sekans Analizi
* GC İçeriği Hesaplayıcı -> Biyoistatistik -> Java I/O, hesaplama
* BLAST Otomasyonu (Java ile NCBI erişimi) Genetik karşılaştırma -> Java HTTP API, XML parsing
* FASTA dosya yöneticisi -> Dosya işleme - Java OOP, Collections
* Görsel gen yapısı çizici	Veri görselleştirme JavaFX
* Genetik veri analiz arayüzü (GUI)	Tam proje JavaFX (isteğe bağlı)
	- FASTA sekansı okuma
	- A, T, C, G oranlarını hesaplama
	- GC yüzdesi bulma
	- Java Map, String, FileReader, BufferedReader yapılarında yetkinlik, Grafik kütüphanesi
* Java ile GC İçeriği Hesaplama + Grafiksel Gösterim
	- Her DNA dizisindeki GC oranını hesaplamak

### gc-visualizer-java - Java İle Grafik Çizimi
	- Tüm sekansları okuyacak
	- Her biri için GC oranını hesaplayacak
	- Sonuçları grafik olarak görselleştirecek (JPanel üzerinden)
	- FASTA dosyasından DNA dizilerini okuma
	- Her dizi için GC oranını hesaplama
	- Java da bu oranları grafiksel olarak çizme

### motif-finder-java - Java ile FASTA parser + motif bulma (Örüntü arama)
* DNA okuma + analiz -> Dosya işlemleri, basit istatistik
* GC içeriği + grafik -> Swing ile görselleştirme
* Motif arama -> egex, veri eşleme, kullanıcı girişi
	- Dosya okuma -> BufferedReader
	- Regex ile motif arama	 -> Pattern, Matcher
	- Kullanıcıdan giriş alma -> Scanner

### orf-finder-java - ORF (Open Reading Frame) Bulucu & Protein Motifi Arayıcı
* Protein sekansında motif ve ORF bulucu 
	- ORF* DNA dizilerinde ATG (başlatma kodonu) ile başlar
	- TAA, TAG, TGA gibi sonlanma kodonlarıyla biter
	- 3 ve 3’ün katı uzunluklarda olur (kodonlar 3 bazdan oluşur)
		* FASTA dosyasından DNA dizilerini okuyacak
		* Her dizideki tüm olası ORF'leri bulacak
		* Kullanıcının verdiği protein motifini (örneğin "MXXK") DNA’dan çevrilmiş sekanslarda arayacak, 
    - Elde edilen ORF’leri, protein dizisine çevirip ekrana bastıracaksın
        * Yapay zeka ile DNA sınıflandırması (Weka entegrasyonu)
        * FASTA dosyası karşılaştırıcı – benzerlik skoru hesaplama
        * Web arayüzü ile genetik analiz (Java + Spring Boot)

### protein-analyzer-web - Protein Analizi
* Protein uzunluğu
* Hidrofobik amino asit oranı
* Belirli amino asit sayıları (örneğin Alanin, Lizin)
* Yaklaşık moleküler ağırlık (g/mol cinsinden)
	- Girilen protein sekansının toplam moleküler ağırlığını hesaplar (g/mol cinsinden)
* Web arayüzünden protein sekansını girilir
* Spring Boot backend’i uzunluk, hidrofobik oran, A/K sayısı gibi analizler yapılır
* Web Tabanlı gösteriir
	- Protein sekansı FASTA dosyasından da yüklenir
	- Sequence JSON -> POST ile arayüzden alınır (frontend - ReactJS)
	- kullanıcılar doğrudan FASTA formatında sekans girerek analiz yapabilir
	- Uygulama bu formatı tanır, başlığı atlar, yalnızca sekansı işler
		- Farklı amino asit istatistikleri (örneğin bazik/asidik oranı)
		- Amino asit grafiksel görselleştirme (bar chart, pie chart)
		- Veritabanı bağlantısı: analiz geçmişi kaydı
		- Spring Boot REST servisine Swagger UI ekleyerek API dokümantasyonu
		- React ile kullanıcı dostu görsel arayüz ile sunulur
* Amino Asit Dağılımının Grafiksel Gösterimi (Bar Chart - Pie Chart)
	* Bir protein dizisinin amino asit dağılımını görselleştirmek, hem yapısal hem de fonksiyonel analiz sağlanır
	* Bar Chart: Amino asitlerin sayısal dağılımını net şekilde gösterir
	* Pie Chart: Amino asitlerin toplam içindeki oranlarını görsel olarak sunar
	* FASTA ile sekans alınır
* Kullanıcı girişi ve analiz geçmişi kaydı (Spring Security - Login İle Kimlik Doğrulama -Yetkilendirme)
	* Her kullanıcı kendi analiz geçmişini görebilmeli
	* ProteinAnalysis entity'si ile yapılan her analiz kaydedilmeli
*  Veritabanına analizlerin kaydı (PostgreSQL)
*  REST API dokümantasyonu (Swagger)
* Sekans motif analizi
* Gelişmiş analizler (bazik/asidik oran, izoelektrik nokta)
	- Bazik/asidik amino asit oranları
	- İzoelektrik nokta tahmini
	- Negatif ve pozitif yük yoğunlukları
		- Asidik aa sayısı --> D (Aspartik asit) ve E (Glutamik asit) sayısı
		- Bazik aa sayısı	--> K (Lizin), R (Arjinin), H (Histidin) sayısı
		- İzoelektrik nokta (pI) --> Protein yükünün nötr olduğu pH değeri (yaklaşık olarak)
* Yük dağılımı ve çözünürlük
* Sekans Motif Tarama - Regex destekli motif taraması
* Motif pozisyonları çıktıda gösterimi - Sekans içinde bu motifin geçtiği pozisyonlar otomatik olarak tespit edilir
* Eşleşen motif pozisyonları listelenir
 - Örn: motif, N-linked glikozilasyon motifidir ve N'nin ardından P olmayan bir amino asit, sonra S/T, ardından yine P olmayan bir amino asit ile oluşması

### protein-aligner-java - Java ile lokal BLAST benzeri protein hizalama (karakter dizisi skoru ile)
* Spring Boot ile basit web arayüzlü protein analiz
* Java ile Protein Sekansı Karşılaştırıcı (BLAST Benzeri Basit Hizalayıcı)
	- FASTA dosyasından iki protein dizisini alır
	- Basit karakter hizalaması yapar (aynı pozisyondaki harf eşleşmelerine göre)
	- Benzerlik skoru ve yüzde benzerlik oranı hesaplar
	- Java + Spring Boot ile bir web arayüz: Protein analiz formu ve sonuçları

 ### Java ile VCF (genetik varyant) Analizi

 ### protein-analyzer-history -  Protein analiz geçmişi

* Docker ile proje container, Docker imajı (Dockerfile - docker-compose.yml)

-----
### Güçlü Yönleri

* Her analiz türü (dna-sequence-analyzer, protein-analyzer-web, orf-finder-java vb.) kendi modülünde yer alıyor. Bu, ölçeklenebilirlik ve bakım açısından büyük avantaj.
* Java + Spring Boot + PostgreSQL + React + Docker + Kafka + Python microservice kombinasyonu, modern biyoinformatik uygulamaları için çok uygun.
* Hem web tabanlı (React + Chart.js) hem desktop tabanlı (JavaFX) görselleştirme ile kullanıcı deneyimi zengin.
* Analiz geçmişi, kullanıcı yönetimi, motif ve ORF aramaları gibi temel bioinformatik ihtiyaçları karşılıyor.
* Gerçek dünyadaki genom/protein analizleri için kritik bir işlev.
* Hem geliştirme süreci hem deployment için hazır yapı, projeyi “gerçek bir ürün” gibi göstermiş.

### İşlem Akışı:
- Kullanıcı web arayüzüne (ReactJS) giriş yapar.
- AuthController backend üzerinden kullanıcı adı/şifre kontrolü yapar.
- Başarılı giriş → JWT Token oluşturulur ve frontend’de saklanır.
- Kullanıcı dashboard’a yönlendirilir.


### Dashboard Özellikleri:
- Analiz geçmişi görüntüleme
- Yeni analiz oluşturma
- VCF, FASTA veya protein dosyası yükleme
- Hızlı motif veya ORF arama

### DNA Analizi Akışı
 * Modül: dna-sequence-analyzer, dna-analyzer-java, gc-visualizer-java

 - Adımlar:

- Kullanıcı FASTA dosyasını yükler.

* dna-sequence-analyzer:
    - Dosyayı okur, sekansları listeye alır.
    - GC oranı ve baz frekanslarını hesaplar.

* gc-visualizer-java:

- Her sekansın GC içeriğini grafikle gösterir.
- Kullanıcı sonuçları dashboard’da görür:
- Sütun grafiği veya bar chart
- GC oranları ve sekans uzunlukları

### Opsiyonel: BLAST Otomasyonu

	- Kullanıcı seçilen sekansı BLAST’a gönderir.
	- XML çıktısı parse edilir, en iyi eşleşmeler ve E-value değerleri dashboard’a yansır.

### Motif ve ORF Arama

* Modül: motif-finder-java, orf-finder-java

- Adımlar:

	- Kullanıcı DNA veya protein sekansını yükler.

* motif-finder-java:

	- Regex tabanlı motif arama
	- Motif pozisyonlarını listeler ve grafikle gösterir

* orf-finder-java:

 	- ORF’leri tespit eder (ATG başlatma, TAA/TAG/TGA sonlandırma)
	- Protein dizisine çevirir
	- Motif aramaları ve olası ORF’ler kullanıcıya listelenir

### Protein Analizi

* Modül: protein-analyzer-web, protein-aligner-java

	- Adımlar:
		- Kullanıcı protein sekansını web arayüzünden girer veya FASTA dosyası yükler.

* protein-analyzer-web backend:

	- Uzunluk, amino asit oranları, moleküler ağırlık hesaplamaları yapar.
	- Bar chart / Pie chart ile dağılımları gösterir

* protein-aligner-java:

	- İki protein sekansı karşılaştırılır
	- Benzerlik skoru ve yüzdelik benzerlik hesaplanır
	- Sonuçlar görselleştirilir ve analiz geçmişine kaydedilir

### Genetik Varyant Analizi

* Modül: vcf-analyzer-java
	- Adımlar:
		- Kullanıcı VCF dosyası yükler
		- Varyantlar backend’de parse edilir
		- REST API üzerinden sonuçlar frontend’e iletilir
		- Kullanıcı, genetik varyantları tablolar ve grafikler üzerinden görüntüler

### Visualizer Modülleri

* Modüller: javafx-visualizer, python-visualizer-service
	- Adımlar:

- JavaFX uygulaması:
	- REST API üzerinden veri çeker
	- GC oranları ve amino asit dağılımı interaktif olarak gösterilir

- Python microservice:
	- Backend’den gelen analiz verilerini matplotlib ile grafikleştirir
	- PNG/SVG olarak frontend veya JavaFX’e döner

### Analiz Geçmişi ve Yönetimi

* Modül: protein-analyzer-history
	- Adımlar:

		- Tüm analizler PostgreSQL veritabanına kaydedilir
		- Dashboard’dan geçmiş analizler görüntülenebilir
		- Kullanıcı filtreleme yapabilir (tarih, sekans tipi, motif varlığı vs.)
		- Docker ile container yönetimi sayesinde tüm servisler izole şekilde çalışır

### CI/CD ve Deployment

* Modül: .github/workflows/ci.yml, docker-compose.yml
	- Akış:

- GitHub Actions:

	- Kod push edildiğinde testler çalışır
	- Backend ve frontend build edilir
	- Docker imajları oluşturulur ve deploy edilir

- Docker Compose:
	- Postgres, Kafka, Backend, Frontend, Python microservice tek komutla ayağa kalkar
	- Tam çalışan demo ortamı hızlı şekilde kurulabilir

#### Akışı (Kullanıcı Perspektifi)

	- Web login → Dashboard
	- DNA veya protein dosyası yükle
	- Analiz tipi seç (GC, motif, ORF, protein özellikleri)
	- Analizi başlat → Sonuçlar görselleştir ve kaydet
	- BLAST veya protein hizalama isteğe bağlı
	- Analiz geçmişine göz at ve gerekirse yeni analiz başlat
---

## Modüller ve Özellikleri

### dna-sequence-analyzer
**İşlevler:**
- DNA dizilerini analiz etme
- FASTA dosyasından çoklu dizileri okuma
- Baz oranı, GC yüzdesi ve sekans uzunluğu hesaplama
- Sonuçları DataFrame içinde tutma
- Frekans karşılaştırmalı grafik çizme (Chart.js veya JavaFX)

**BLAST Otomasyonu:**
- NCBI BLAST API kullanımı
- XML parser ile sonuç işleme
- En iyi eşleşen sekanslar ve E-value filtreleme
---
### dna-analyzer-java
- GC ve A/T/C/G oranı hesaplama
- FASTA dosya yöneticisi (Java OOP)
- Görsel gen yapısı çizimi (JavaFX)
- Tam veri analizi GUI (opsiyonel)
---
### gc-visualizer-java
- Tüm diziler için GC oranı hesaplama
- Grafiksel gösterim (JPanel veya JavaFX)
- FASTA dosyasından dizileri okuma
---
### motif-finder-java
- DNA motif tarama (regex tabanlı)
- GC içeriği ve basit istatistik
- Dosya okuma (BufferedReader), motif arama (Pattern/Matcher)
- Kullanıcı girişi ile motif tarama

---

### orf-finder-java
- ORF bulma: ATG başlatma, TAA/TAG/TGA sonlandırma
- 3 bazlık kodonlarla ORF tespiti
- Protein motiflerini FASTA dizilerinde arama
- ORF’leri protein dizisine çevirme
- Opsiyonel: DNA sınıflandırma (Weka), FASTA karşılaştırma

---

### protein-analyzer-web 
- Protein uzunluğu, amino asit oranları, moleküler ağırlık
- Web UI ile kullanıcı girişi (ReactJS + Chart.js)
- REST API ile analiz hesaplama
- FASTA dosyası yükleme
- Amino asit dağılımını grafiksel gösterim (Bar/Pie Chart)
- Veritabanına analiz kaydı (PostgreSQL)
- Swagger ile API dokümantasyonu
- Kullanıcı kimlik doğrulama ve analiz geçmişi (Spring Security)

---

### protein-aligner-java
- BLAST benzeri protein hizalama
- FASTA dosyasından iki protein dizisi alır
- Karakter hizalaması ve yüzde benzerlik hesaplar
- Web UI ile sonuç gösterimi

---

### vcf-analyzer-java 
- VCF dosyalarını okuma ve genetik varyant analizi
- REST API üzerinden veri erişimi

---

### protein-analyzer-history
- Analiz geçmişi kaydı ve yönetimi
- Docker ile container yönetimi

---

### javafx-visualizer
- Desktop DNA/Protein görselleştirme (JavaFX)
- GC oranları ve amino asit dağılımı çizimleri

---

### python-visualizer-service
- Matplotlib ile grafiksel analiz microservice
- REST API ile backend’e veri gönderimi


## Backend Örnek Dosyalar

Aşağıdaki `pom.xml`, `application.yml`, `Dockerfile`, `docker-compose.yml` (köke), örnek entity, DTO, repository, service, controller, güvenlik konfigürasyonu ve Kafka producer.

**1) backend/pom.xml **

```xml
<!-- root pom -->
<project xmlns="http://maven.apache.org/POM/4.0.0" ...>
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.bio</groupId>
  <artifactId>backend</artifactId>
  <version>0.0.1-SNAPSHOT</version>
  <packaging>pom</packaging>
  <modules>
    <module>backend-core</module>
    <module>backend-service</module>
    <module>backend-web</module>
    <module>backend-kafka</module>
  </modules>
  <dependencyManagement> ... spring-boot-dependencies ...</dependencyManagement>
</project>
```

**2) backend/application.yml**

```yaml
server:
  port: 8080
spring:
  datasource:
    url: jdbc:postgresql://postgres:5432/biosuite
    username: biosuite
    password: secret
  jpa:
    hibernate:
      ddl-auto: update
kafka:
  bootstrap-servers: kafka:9092
jwt:
  secret: very-secret-key
  expiration-ms: 3600000
```

**3) backend/Dockerfile (özet)**

```dockerfile
FROM eclipse-temurin:17-jre
ARG JAR_FILE=backend-web/target/backend-web-0.0.1-SNAPSHOT.jar
COPY ${JAR_FILE} app.jar
ENTRYPOINT ["java","-jar","/app.jar"]
```

**4) docker-compose.yml (kök — özet)**

* Servisler: postgres, zookeeper, kafka, backend, frontend, python-visualizer
  (Belge içinde tam `docker-compose.yml` örneği eklendi.)

**5) Örnek Entity: User (backend-core/src/main/java/com/bio/core/entities/User.java)**

```java
@Entity
public class User {
  @Id @GeneratedValue UUID id;
  private String username;
  private String email;
  private String passwordHash;
  private String roles; // CSV
  private Instant createdAt;
}
```

**6) Örnek Repository: UserRepository**

```java
public interface UserRepository extends JpaRepository<User, UUID> {
  Optional<User> findByUsername(String username);
}
```

**7) Örnek Service: AuthService (özet)**

* register(userDto), login(credentials) -> returns JWT

**8) Örnek Controller: AuthController (backend-web)**

* `/auth/register`, `/auth/login`

**9) Güvenlik: SecurityConfig (Spring Security + JWT özet)**

* BCryptPasswordEncoder, JWT filter, role-based access for endpoints

**10) Kafka Producer örneği (backend-kafka)**

* JobProducer.sendAnalysisJob(AnalysisJobDto job)

---

## Frontend Örnek Dosyalar

Aşağıdaki frontend başlangıç dosyaları eklendi: `package.json`, `vite.config.js`, `src/index.jsx`, `src/App.jsx`, örnek sayfalar, componentler ve SCSS dosyaları.

**1) package.json (özet)**

```json
{
  "name": "bioinformatics-frontend",
  "version": "0.1.0",
  "private": true,
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.4.0",
    "chart.js": "^4.0.0",
    "axios": "^1.2.0"
  },
  "scripts": { "dev": "vite", "build": "vite build", "preview": "vite preview" }
}
```

**2) src/index.jsx / src/App.jsx**

* Basit router: Login, Dashboard, AnalysisCreate, AnalysisDetail

**3) Örnek component: SequenceUploader.jsx**

* FASTA dosya yükleme ve metin alanı, POST `/api/v1/analyses`

**4) SCSS**

* `src/styles/_variables.scss`, `_mixins.scss`, `_layout.scss`, `_components.scss`, `main.scss` (tam içerikler eklendi)

---

## Python Visualizer Service

* `python-visualizer-service/app.py` (FastAPI örneği) endpoint: `/plot` (POST: JSON analiz verisi -> döner PNG/SVG)
* requirements.txt ve Dockerfile eklendi

---

## JavaFX Visualizer

* Proje iskeleti `javafx-visualizer/` eklendi. Masaüstü uygulama REST API üzerinden sonuç çeker ve interaktif grafik gösterir.

---

## CI/CD (GitHub Actions) Örneği

`.github/workflows/ci.yml` taslağı eklendi: checkout, setup JDK 17, mvn -B package, build frontend, test, docker build & push adımları.

---

## Test Konfigürasyonları

* Backend: JUnit5 + Mockito + Testcontainers (Postgres, Kafka) örnek test sınıfı taslağı eklendi.
* Frontend: Jest + React Testing Library başlangıç

---
### Güçlü Yönleri

* Her analiz türü (dna-sequence-analyzer, protein-analyzer-web, orf-finder-java vb.) kendi modülünde yer alıyor. Bu, ölçeklenebilirlik ve bakım açısından büyük avantaj.
* Java + Spring Boot + PostgreSQL + React + Docker + Kafka + Python microservice kombinasyonu, modern biyoinformatik uygulamaları için çok uygun.
* Hem web tabanlı (React + Chart.js) hem desktop tabanlı (JavaFX) görselleştirme ile kullanıcı deneyimi zengin.
* Analiz geçmişi, kullanıcı yönetimi, motif ve ORF aramaları gibi temel bioinformatik ihtiyaçları karşılıyor.
* Gerçek dünyadaki genom/protein analizleri için kritik bir işlev.
* Hem geliştirme süreci hem deployment için hazır yapı, projeyi “gerçek bir ürün” gibi göstermiş.

### İşlem Akışı:
- Kullanıcı web arayüzüne (ReactJS) giriş yapar.
- AuthController backend üzerinden kullanıcı adı/şifre kontrolü yapar.
- Başarılı giriş → JWT Token oluşturulur ve frontend’de saklanır.
- Kullanıcı dashboard’a yönlendirilir.


### Dashboard Özellikleri:
- Analiz geçmişi görüntüleme
- Yeni analiz oluşturma
- VCF, FASTA veya protein dosyası yükleme
- Hızlı motif veya ORF arama

### DNA Analizi Akışı

 * Modül: dna-sequence-analyzer, dna-analyzer-java, gc-visualizer-java

 - Adımlar:
    * Kullanıcı FASTA dosyasını yükler.

* dna-sequence-analyzer:
    - Dosyayı okur, sekansları listeye alır.
    - GC oranı ve baz frekanslarını hesaplar.

* gc-visualizer-java:
    - Her sekansın GC içeriğini grafikle gösterir.
    - Kullanıcı sonuçları dashboard’da görür:
    - Sütun grafiği veya bar chart
    - GC oranları ve sekans uzunlukları

### Opsiyonel: BLAST Otomasyonu

	- Kullanıcı seçilen sekansı BLAST’a gönderir.
	- XML çıktısı parse edilir, en iyi eşleşmeler ve E-value değerleri dashboard’a yansır.

### Motif ve ORF Arama

* Modül: motif-finder-java, orf-finder-java

- Adımlar:
	- Kullanıcı DNA veya protein sekansını yükler.

* motif-finder-java:
	- Regex tabanlı motif arama
	- Motif pozisyonlarını listeler ve grafikle gösterir

* orf-finder-java:
 	- ORF’leri tespit eder (ATG başlatma, TAA/TAG/TGA sonlandırma)
	- Protein dizisine çevirir
	- Motif aramaları ve olası ORF’ler kullanıcıya listelenir

### Protein Analizi

* Modül: protein-analyzer-web, protein-aligner-java
	- Adımlar:
		- Kullanıcı protein sekansını web arayüzünden girer veya FASTA dosyası yükler.

* protein-analyzer-web backend:

	- Uzunluk, amino asit oranları, moleküler ağırlık hesaplamaları yapar.
	- Bar chart / Pie chart ile dağılımları gösterir

* protein-aligner-java:

	- İki protein sekansı karşılaştırılır
	- Benzerlik skoru ve yüzdelik benzerlik hesaplanır
	- Sonuçlar görselleştirilir ve analiz geçmişine kaydedilir

### Genetik Varyant Analizi

* Modül: vcf-analyzer-java
	- Adımlar:
		- Kullanıcı VCF dosyası yükler
		- Varyantlar backend’de parse edilir
		- REST API üzerinden sonuçlar frontend’e iletilir
		- Kullanıcı, genetik varyantları tablolar ve grafikler üzerinden görüntüler

### Visualizer Modülleri

* Modüller: javafx-visualizer, python-visualizer-service
	- Adımlar:

- JavaFX uygulaması:
	- REST API üzerinden veri çeker
	- GC oranları ve amino asit dağılımı interaktif olarak gösterilir

- Python microservice:
	- Backend’den gelen analiz verilerini matplotlib ile grafikleştirir
	- PNG/SVG olarak frontend veya JavaFX’e döner

### Analiz Geçmişi ve Yönetimi

* Modül: protein-analyzer-history
	- Adımlar:
		- Tüm analizler PostgreSQL veritabanına kaydedilir
		- Dashboard’dan geçmiş analizler görüntülenebilir
		- Kullanıcı filtreleme yapabilir (tarih, sekans tipi, motif varlığı vs.)
		- Docker ile container yönetimi sayesinde tüm servisler izole şekilde çalışır
### CI/CD ve Deployment

* Modül: .github/workflows/ci.yml, docker-compose.yml
	- Akış:

- GitHub Actions:
	- Kod push edildiğinde testler çalışır
	- Backend ve frontend build edilir
	- Docker imajları oluşturulur ve deploy edilir

- Docker Compose:
	- Postgres, Kafka, Backend, Frontend, Python microservice tek komutla ayağa kalkar
	- Tam çalışan demo ortamı hızlı şekilde kurulabilir

#### Akışı (Kullanıcı Perspektifi)

	- Web login → Dashboard
	- DNA veya protein dosyası yükle
	- Analiz tipi seç (GC, motif, ORF, protein özellikleri)
	- Analizi başlat → Sonuçlar görselleştir ve kaydet
	- BLAST veya protein hizalama isteğe bağlı
	- Analiz geçmişine göz at ve gerekirse yeni analiz başlat
--