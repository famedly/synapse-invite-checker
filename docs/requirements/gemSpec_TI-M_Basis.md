# gemSpec_TI-M_Basis V1.2.0

> **Wortlaut der gematik, wird wörtlich zitiert.** Code und Tests zitieren die Sätze
> dieser Datei über Duvet. Nichts umformulieren, glätten oder übersetzen: die Datei
> wird von `scripts/requirements/convert.py` aus der veröffentlichten Spezifikation
> erzeugt, siehe [README](../../scripts/requirements/README.md).

Quelle: <https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Basis/gemSpec_TI-M_Basis_V1.2.0/>

### A_25528

- Titel: Kein Bridging
- Verbindlichkeit: MUSS
- Kapitel: 2.1 TI-Messenger Föderation
- Stand: 2025-11-26

Ein serverseitiges Bridging zu anderen Messaging-Protokollen DARF NICHT vom TI-M FD unterstützt werden.

### A_25641-01

- Titel: Matrix Spezifikationsversion
- Verbindlichkeit: MUSS
- Kapitel: 2.2 Matrix
- Stand: 2024-09-26

Als Basis MUSS die Matrix Spezifikation in der Version 1.11 verwendet werden.

### A_25304

- Titel: Nachnutzung bestehender Authentifizierungsverfahren
- Verbindlichkeit: KANN
- Kapitel: 2.5.1 Authentifizierungs-Dienst für Akteure
- Stand: 2025-10-10

Anbieter des TI-Messenger-Dienstes KÖNNEN für die Authentisierung von Akteuren in der Rolle "User" bestehende Authentifizierungsverfahren der Organisation nachnutzen.

### A_25305

- Titel: Verantwortung der Organisation bei Nachnutzung bestehender Authentifizierungsverfahren
- Verbindlichkeit: MUSS
- Kapitel: 2.5.1 Authentifizierungs-Dienst für Akteure
- Stand: 2025-10-10

Werden bestehende Authentifizierungsverfahren der Organisation für die Authentisierung von Akteuren in der Rolle "User" nachgenutzt, MÜSSEN Anbieter die Organisation und die Administratoren explizit darauf hinweisen, dass die Sicherheit der Nutzerauthentisierung damit in die Verantwortung der Organisation gegeben wird.

### A_25306

- Titel: Kontrolle über genutzte Authentifizierungsverfahren
- Verbindlichkeit: MUSS
- Kapitel: 2.5.1 Authentifizierungs-Dienst für Akteure
- Stand: 2025-10-10

Der Anbieter MUSS sicherstellen, dass Authentifizierungsverfahren, die von einer Organisation für die Authentisierung von Akteuren in der Rolle "User" verwendet werden, unter Kontrolle der Organisation sind und entsprechende Authentisierungsmittel von dieser verwaltet und gesperrt werden können. Selbiges gilt, wenn der Anbieter die Nachnutzung bestehender Authentifizierungsverfahren der Organisation ermöglicht.

### A_25307

- Titel: Verwendung von 2FA
- Verbindlichkeit: MUSS
- Kapitel: 2.5.1 Authentifizierungs-Dienst für Akteure
- Stand: 2025-10-10

Der Anbieter MUSS sicherstellen, dass zur Authentisierung mindestens zwei Faktoren verwendet werden und die Sicherheitsempfehlungen des BSI [BSI 2-Faktor] Berücksichtigung finden.

### A_25308

- Titel: Resilienz der 2FA
- Verbindlichkeit: MUSS
- Kapitel: 2.5.1 Authentifizierungs-Dienst für Akteure
- Stand: 2025-10-10

Als 2. Faktor MUSS ein Verfahren gewählt werden, dass vom BSI hinsichtlich seiner Resilienz gegenüber Angriffen aus der Ferne mindestens mit "mittel" bewertet wurde [BSI 2-Faktor].

### A_25491

- Titel: Bereitstellung von Datenschutzinformationen
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Der TI-M Client MUSS für den Akteur klar erkennbar Datenschutzinformationen bereitstellen.

### A_25495

- Titel: Anzeige von Fehlern beim Versand
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Der TI-M Client MUSS den Nutzer über Fehler beim Versand informieren.

### A_25512

- Titel: Trennung von Mandanten
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

TI-M Clients MÜSSEN verhindern, dass bei geteilten Endgeräten ein Akteur des TI-M Clients auf Daten oder Funktionen eines anderen Akteurs des TI-M Clients auf diesem Gerät zugreifen kann.

### A_25513

- Titel: Mandantentrennung nicht durch Betriebssystem
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Für den Schutz der Daten verschiedener Mandanten, DARF sich der TI-Messenger Client NICHT darauf verlassen, dass seitens des Betriebssystems eine Trennung von Nutzern vorgenommen wird, welche den Zugriff auf Daten anderer Akteure verhindert, da derartige Funktionalität nicht notwendigerweise genutzt wird.

### A_25519

- Titel: Schnittstelle für Virenscanner
- Verbindlichkeit: KANN
- Kapitel: 3.1 TI-M Client
- Stand: 2025-11-10

TI-M Clients KÖNNEN über Schnittstellen und Funktionen verfügen, mit denen empfangene entschlüsselte Dateien zur Überprüfung auf Schadsoftware an Virenscanner übergeben werden, bevor diese verarbeitet werden.

### A_25520

- Titel: Vorgehen bei Meldung von Schadsoftware
- Verbindlichkeit: SOLL
- Kapitel: 3.1 TI-M Client
- Stand: 2024-09-24

Nutzt ein TI-M Client die Möglichkeit zur Prüfung von Inhalten durch einen Virenscanner und meldet dieser Virenscanner das Vorhandensein von Schadsoftware im geprüften Inhalt, SOLL der TI-M Client diesen Inhalt verwerfen.

### A_25521

- Titel: Information über Vorgehen bei Meldung von Schadsoftware
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Verwirft der TI-M Client Inhalte, MUSS der Akteur darüber sowie über den Grund informiert werden.

### A_25522

- Titel: Fehlschlag der Prüfung auf Schadsoftware
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Nutzt ein TI-M Client die Möglichkeit zur Prüfung von Inhalten durch einen Virenscanner und meldet dieser Virenscanner ein Fehlschlagen der Prüfung, MUSS der TI-M Client den Akteur über den Prüfstatus und die mögliche Gefahr informieren.

### A_25523

- Titel: Keine Ausführung aktiver Inhalte
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Verfügt der TI-M Client über eine Funktion, Dokumente direkt über den TI-M Client ohne Nutzung von Third-Party Software anzuzeigen, MUSS er die Ausführung von aktiven Inhalten verhindern.

### A_25524

- Titel: Anzeige von Metadaten
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Verfügt der TI-M Client über eine Funktion, Dokumente direkt über den TI-M Client ohne Nutzung von Third-Party Software anzuzeigen, MUSS er es ebenfalls ermöglichen, zugehörige Metadaten auch ohne Öffnen oder Herunterladen der Datei selbst einzusehen.

### A_25525

- Titel: Information über Gefahren von Schadsoftware
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Der TI-M Client MUSS den Akteur darüber informieren, dass Dokumente Schadsoftware enthalten können und welche Maßnahmen der Akteur zum Selbstschutz vornehmen kann.

### A_25569

- Titel: Einbringung von Schlüsseln und Token
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

TI-M Client-Hersteller MÜSSEN sicherstellen, dass Schlüssel und Token sicher in den TI-M Client eingebracht werden, das heißt unter Nutzung der von der Spezifikation und dem Matrix-Protokoll vorgesehenen Abläufe und Verfahren. In diesem Sinne werden die verschiedenen Token (siehe Tabelle 2) mittels TLS-gesicherter Verbindung zum jeweiligen Fachdienst eingebracht, der diese nach erfolgreichem Handshake ausstellt. Die Einbringung von Schlüsseln folgt den Vorgaben und Funktionen des Matrix-Protokolls (SSSS, Key Sharing, Wiederherstellung aus verschlüsseltem Offline-Backup, Key Agreement, Schlüsselfortschreibung).

### A_25570

- Titel: Speicherung von Schlüsseln und Token
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

TI-M Client-Hersteller MÜSSEN technisch sicherstellen, dass Schlüssel und Token nicht in andere Speicher ausgelagert werden können, als die dafür vorgesehenen Speicher der TI-M Clients oder dem [SSSS] des beteiligten Matrix-Homeservers.

### A_26435

- Titel: Ver- und Entschlüsselung
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-11-29

Die Ver- und Entschlüsselung MUSS lokal auf dem TI-M Client erfolgen.

### A_25573

- Titel: Verwendung von TLS zur Kommunikation mit dem Fachdienst und VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

TI-M Clients MÜSSEN mit anderen Komponenten des TI-M Dienstes sowie dem VZD-FHIR-Directory über TLS kommunizieren und die dafür erforderlichen Verfahren unterstützen. Hierzu gelten die Festlegungen der [gemSpec_Krypt].

### A_25580

- Titel: Sicherheitsrisiken von Software Bibliotheken minimieren
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Der TI-M Client MUSS Maßnahmen umsetzen, um die Auswirkung von unentdeckten Schwachstellen in benutzten Software-Bibliotheken zu minimieren.

### A_25584

- Titel: Selbst-Update des TI-M Clients aus vertrauenswürdigen Quellen
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Lädt und appliziert ein TI-M Client Selbstaktualisierungen, so MUSS er sicherstellen, dass Updates nur von bekannten und vertrauenswürdigen Quellen bezogen werden, nachdem die Authentizität der Quelle technisch erfolgreich verifiziert wurde.

### A_25598

- Titel: Einsatz auditierter Verschlüsselung
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

TI-M Clients MÜSSEN für die Verschlüsselung von Nachrichten eine auditierte und für ausreichend sicher befundene Implementierung von Olm/Megolm verwenden.

### A_25599

- Titel: Verwendung anderer Implementierungen von Olm/Megolm
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-06-10

Sollte für die Umsetzung von Olm/Megolm eine andere Implementierung als eine der von der gematik vorgesehenen genutzt werden, MUSS der Hersteller einen Sicherheitsnachweis erbringen, welcher nach Art, Umfang und Ergebnis den Audits von Vodozemac und libolm entspricht und von nachweislich geeigneten und vom Hersteller unabhängigen Personen erbracht wurde.

### A_25501-01

- Titel: Sperre des TI-Messenger Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2025-11-26

Es MUSS sichergestellt sein, dass der Zugriff auf den TI-M Client, der kein Web-Client ist, erst nach Authentisierung gegenüber dem TI-M Client möglich ist. Mit Authentisierung ist die Überwindung einer App-Sperre gemeint.

### A_26023-01

- Titel: Mehr-Faktor-Authentisierung für den TI-M Client zzgl. Ersatzverfahren
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-08-08

Der TI-M Client MUSS, da er medizinische Daten lokal zwischenspeichern kann, dem Akteur mindestens eine Authentisierungsart mit mehreren Faktoren für die Überwindung der App-Sperre (des TI-M Clients) anbieten.

### A_25502-01

- Titel: Entsperrung per Biometrie
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-08-15

Wird für die Überwindung der App-Sperre zum Zugriff auf den TI-M Client das Mittel Biometrie als möglicher Faktor für die Authentisierung angeboten, MUSS es den Vorgaben aus [gemSpec_IDP_Sek], Kapitel 4.3.2.2 ("Nutzung von Biometrie") genügen.

### A_26024

- Titel: Hinweise zu Authentisierungsarten
- Verbindlichkeit: SOLL
- Kapitel: 3.1 TI-M Client
- Stand: 2024-12-04

Der TI-M Client SOLL dem Akteur die verfügbaren Authentisierungsarten in verständlicher Form darstellen und erklärende Hinweise zur Verfügung stellen.

### A_25503-02

- Titel: Notwendigkeit der Entsperrung
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-12-04

Die Überwindung der Sperre zum Zugriff auf den TI-M Client MUSS unter folgenden Bedingungen gefordert werden:

- nach jedem Start der Anwendung,

- nach jedem Benutzerwechsel am Betriebssystem,

- bei aktivierter App-Sperre

### A_26512-01

- Titel: Inaktivitätsintervall für die Notwendigkeit der Entsperrung
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-12-06

Der TI-M Client MUSS den Zugriffsschutz der App nach spätestens 20 Minuten Inaktivität (Zeitspanne nach der letzten Nutzer-Aktivität) aktivieren.

### A_27054

- Titel: Konfigurierbares Inaktivitätsintervall
- Verbindlichkeit: KANN
- Kapitel: 3.1 TI-M Client
- Stand: 2024-12-06

Der TI-M Client KANN das Inaktivitätsintervall, nach dem erneut eine Entsperrung des TI-M Clients notwendig ist, dem Nutzer als konfigurierbar anbieten.

### A_26446

- Titel: Wechsel auf stärkeres Authentisierungsverfahren
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2024-08-09

Hat der Akteur ein niederschwelliges Verfahren zur Überwindung der App-Sperre gewählt, MUSS der TI-M Client dem Akteur jederzeit die Möglichkeit bieten, wieder auf ein stärkeres Verfahren zu wechseln.

### A_26227-01

- Titel: Längenbegrenzung von Annotationen in Reactions
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client
- Stand: 2025-11-07

Der TI-M Client MUSS sicherstellen, dass der Wert des Attributes key im Event-Content in Events des Typs m.reaction beim Erzeugen die Länge eines einzelnen Unicode-Characters bzw. dessen Code Point Repräsentation nicht überschreitet.

### A_25472-01

- Titel: Nutzer Sessions Anzeige
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2025-11-26

Der Org-Admin-Client MUSS mindestens device_id, display_name, last_seen_ip, last_seen_ts zu aktiven Sessions von Devices anzeigen. Der Inhalt von last_seen_ts MUSS in ein gültiges Datumsformat bestehend aus dem Datum und Uhrzeit umgewandelt werden.

### A_25473

- Titel: Akteur abmelden
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-09-26

Der Org-Admin-Client MUSS dem Org-Admin die Möglichkeit bieten die Access-Token & Refresh-Token der einzelnen Devices oder aller Devices zu invalidieren, um den Akteur abzumelden.

### A_25474

- Titel: Infomeldungen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-06-10

Der Org-Admin-Client MUSS das Senden von Informationen/Systemmeldungen an die an einem Messenger-Service angemeldeten TI-M Clients ermöglichen.

### A_26394-01

- Titel: Administration von Benutzeraccounts
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-12-06

Der Org-Admin-Client MUSS folgende Verwaltungsaktionen, bezogen auf die Nutzer von Messenger-Services, die durch die eigene Organisation verwaltet werden, unterstützen:

- Auflisten der Gesamtmenge dieser Nutzer

- Löschen oder dauerhaftes Deaktivieren eines Nutzers

### A_26395

- Titel: Administration von Geräten
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-09-26

Der Org-Admin-Client MUSS folgende Verwaltungsaktionen, bezogen auf die Nutzer von Messenger-Services und deren Geräte, die durch die eigene Organisation verwaltet werden, unterstützen:

- Anzeigen aller Geräte bzw. Gerätebindungen eines Nutzers

- Löschen von Geräten und deren Nutzerzuordnung

### A_26396

- Titel: Org-Admin Authentisierung und Rollenwechsel
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-09-26

Der TI-M Client MUSS zur Erlangung der Rolle "Org-Admin" eine Authentisierung des Akteurs für diese Rolle erzwingen. Dieses gilt auch für einen Wechsel in diese Rolle aus einer bestehenden anderen Rolle.

### A_25601

- Titel: Separate Benutzeroberflächen für Administration und Kommunikation
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.2 TI-M Client für Akteure in der Rolle "User"
- Stand: 2024-09-26

TI-M Clients, die sowohl als Client für die Kommunikation, als auch als Org-Admin-Client genutzt werden, MÜSSEN zur Bereitstellung der Funktionalitäten für die jeweilige Rolle separate User-Interfaces verwenden, welche die für den jeweiligen Zweck relevanten Informationen anzeigen und Funktionen bereitstellen.

### A_25398-01

- Titel: QR-Code erstellen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-09-26

Der TI-M Client für mobile Szenarien MUSS eine Funktion bereitstellen, 2D-Barcodes zu erstellen und diese auf dem Display des Endgerätes anzuzeigen. Hierbei MUSS der 2D-Code in eine QR-Code-Darstellung gemäß ISO/IEC 18004:2006 kodiert werden. Als Inhalt für die Generierung des 2D-Codes MÜSSEN mindestens die Felder des folgenden vCard-Objektes verwendet werden:

| BEGIN:VCARD VERSION:4.0 FN:<displayname aus dem Matrix User Profil> IMPP:<Matrix-URI> END:VCARD

Der Aufbau der Matrix-URI MUSS gemäß [Matrix Appendices/#uris] gebildet werden.

### A_25422-01

- Titel: QR-Code verarbeiten
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-09-26

Der TI-M Client für mobile Szenarien MUSS eine Funktion bereitstellen, die es dem Akteur erlaubt, über die Kamera des Endgerätes einen 2D-Barcode (in einer QR-Code-Darstellung) einzuscannen. Der TI-Messenger MUSS den eingescannten 2D-Code gemäß ISO/IEC 18004:2006 decodieren und mindestens den Inhalt aus den Parametern FN und IMPP dem Akteur anzeigen, damit dieser die Daten in seine Kontaktliste übernehmen kann.

### A_25496

- Titel: Keine dauerhafte Standortdatenerhebung
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-06-10

Der TI-M Client DARF Standortdaten NICHT dauerhaft erheben.

### A_25500

- Titel: Auslösung der Standorterhebung
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-06-10

Bei der Erhebung von Standortdaten MUSS sichergestellt sein, dass diese Erhebung ausschließlich durch einen menschlichen Benutzer ausgelöst wird und nach Beendigung des Anwendungsfalls, der die Standortdaten erhebt, diese wieder aus dem TI-M Client-Kontext gelöscht werden.

### A_25527

- Titel: Prüfung der Geräteintegrität
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-06-10

TI-M Clients für mobile Plattformen MÜSSEN prüfen, ob ein Rooting des Gerätes vorliegt. Ist dies der Fall, MUSS dem Nutzer eine Warnung angezeigt werden und der Versand von Anhängen verhindert werden.

### A_25535

- Titel: Abschottung von Inhalten auf mobilen Plattformen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-06-10

TI-M Clients für mobile Plattformen MÜSSEN sicherstellen, dass Daten, die lokal durch den TI-M Client selbst gespeichert und nicht explizit durch den Nutzer für die Verwendung in anderen Kontexten exportiert wurden, in einem geschützten Speicherbereich auf dem Endgerät abgelegt werden. Hierzu genügen die von mobilen Betriebssystemen üblicherweise zur Verfügung gestellten Mechanismen wie die Verschlüsselung des Dateisystems und die Kapselung von Anwendungen untereinander.

### A_25579

- Titel: Schutz gegen OWASP Mobile Top 10 Risiken
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client für mobile Szenarien
- Stand: 2024-06-10

Hersteller von TI-M Clients für mobile Szenarien MÜSSEN für die von ihnen angebotenen mobilen TI-M Clients gewährleisten, dass der Client resistent bezüglich der im aktuellen und den beiden vorherigen OWASP Mobile Top 10 Report(s) ausgewiesenen Risiken ist.

### A_25497

- Titel: Schutz gespeicherter Daten in Desktop-Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.2 TI-M Client für stationäre Szenarien
- Stand: 2024-06-10

Handelt es sich bei dem TI-M Client um eine Desktop-Applikation, MUSS dieser für empfangene und gesendete Daten, die nicht explizit durch den Nutzer für die Verwendung in anderen Kontexten exportiert wurden, gewährleisten, dass diese im Falle der Speicherung auch nur durch den TI-M Client und nach Authentifizierung des jeweiligen Nutzers gelesen werden können.

### A_25396

- Titel: Client-Server API
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3 Matrix Spezifikation
- Stand: 2025-11-10

TI-M Clients MÜSSEN die clientspezifischen Anteile der Matrix Client-Server API gemäß [Client-Server API] umsetzen.

### A_25345

- Titel: Appendices TI-M Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3 Matrix Spezifikation
- Stand: 2025-11-10

TI-M Clients MÜSSEN die [Matrix Appendices] gemäß der Matrix-Spezifikationen umsetzen.

### A_25395-03

- Titel: Matrix Module
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.1 Umdefinition der Module
- Stand: 2025-11-26

Die folgende Tabelle listet die Module aus der Matrix Spezifikation und die Neudefinition der Vorgaben.

Tabelle 3: Matrix Module

| Modul | Web-Anwendung | mobile Szenarien | stationäre Szenarien

| Content Repository | MUSS | MUSS | MUSS

| Direct Messaging | MUSS | MUSS | MUSS

| Ignoring Users | KANN | KANN | KANN

| Instant Messaging | MUSS | MUSS | MUSS

| Presence | MUSS | MUSS | MUSS

| Push Notifications | KANN | MUSS | KANN

| Receipts | MUSS | MUSS | MUSS

| Room History Visibility | MUSS | MUSS | MUSS

| Room Upgrades | MUSS | MUSS | MUSS

| Third-party Invites | DARF NICHT | DARF NICHT | DARF NICHT

| Typing Notifications | MUSS | MUSS | MUSS

| User and Room Mentions | MUSS | MUSS | MUSS

| Voice over IP | KANN | KANN | KANN

| Client Config | MUSS | MUSS | MUSS

| Device Management | MUSS | MUSS | MUSS

| End-to-End Encryption | MUSS | MUSS | MUSS

| Event Annotations and Reactions | MUSS3 / KANN4 | MUSS3 / KANN4 | MUSS3 / KANN4

| Event Context | KANN | KANN | KANN

| Event Replacements | MUSS | MUSS | MUSS

| Fully Read Markers | MUSS | MUSS | MUSS

| Guest Access | DARF NICHT | DARF NICHT | DARF NICHT

| Moderation Policy Lists | DARF NICHT | DARF NICHT | DARF NICHT

| OpenID | MUSS | MUSS | MUSS

| Reference Relations | KANN | KANN | KANN

| Reporting Content | KANN | KANN | KANN

| Rich replies | KANN | KANN | KANN

| Room Previews | KANN | KANN | KANN

| Room Tagging | KANN | KANN | KANN

| SSO Client Login/Authentication | MUSS | MUSS | MUSS

| Secrets | MUSS | MUSS | MUSS

| Send-to-Device Messaging | MUSS | MUSS | MUSS

| Server Access Control Lists (ACLs) | KANN | KANN | KANN

| Server Administration | MUSS1 / KANN2 | MUSS1 / KANN2 | MUSS1 / KANN2

| Server Notices | MUSS | MUSS | MUSS

| Server Side Search | KANN | KANN | KANN

| Spaces | KANN | KANN | KANN

| Sticker Messages | KANN | KANN | KANN

| Third Party Networks | DARF NICHT | DARF NICHT | DARF NICHT

| Threading | DARF NICHT | DARF NICHT | DARF NICHT

1 für Akteure in der Rolle "Org-Admin" (Org-Admin-Client) 2 für Akteure in der Rolle "User" 3 Fähigkeit zur Verarbeitung und Anzeige 4 Fähigkeit zur Erzeugung

### A_25323-01

- Titel: Standardeinstellungen beim Anlegen von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.2 Raumerzeugung und Öffentlichkeit von Räumen
- Stand: 2025-11-26

Der TI-M Client MUSS beim Anlegen eines Raumes als Default folgende Einstellungen anbieten:

- Join Rule: invite

- History Visibility: invited

- Room Directory Visibility: private

- Verschlüsselung: aktiv

### A_28145

- Titel: Versenden von msgtypes
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.3 Instant Messaging
- Stand: 2025-11-26

TI-M Clients MÜSSEN ihren Akteuren ermöglichen Nachrichten mit den msgtypes m.text und m.file zu versenden.

### A_28146

- Titel: Empfang und Darstellung von msgtypes
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.3 Instant Messaging
- Stand: 2025-11-26

TI-M Clients MÜSSEN alle unter [Client-Server API/#mroommessage-msgtypes] aufgeführten msgtypes empfangen und so darstellen können, dass die Inhalte dem Akteur zugänglich sind.

### A_26514

- Titel: Mathematical Messages
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.3.3 Instant Messaging
- Stand: 2025-08-08

TI-M Clients DÜRFEN LaTeX-basierte mathematische Ausdrücke1 NICHT unterstützen. 1 [Client-Server API/#mathematical-messages]

### A_25559

- Titel: Unterstützung von Olm und Megolm
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

TI-M Clients MÜSSEN eine Ende-zu-Ende-Verschlüsselung auf Basis von Olm und Megolm unterstützen und dafür der Matrix-Spezifikation gemäß [Client-Server API/#end-to-end-encryption] folgen.

### A_25517

- Titel: Größe versendeter Inhalte
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-07

TI-M Clients MÜSSEN in der Lage sein, Dateien mit einer Größe von mindestens 100 MB zu versenden.

### A_25518

- Titel: Beschränkung der Größe versendeter Inhalte
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-10

TI-M Clients MÜSSEN die in m.upload.size definierte Größenbeschränkung zu versendender Inhalte berücksichtigen.

### A_25557

- Titel: Device Verification, Cross-Signing und SSSS für TI-Messenger Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

TI-M Clients MÜSSEN die Funktionen Cross-Signing und Secure Secret Storage and Sharing ([SSSS]) zur Device Verification unterstützen und dafür der Matrix-Spezifikation gemäß [Client-Server API/#sharing-keys-between-devices] folgen.

### A_26196

- Titel: Unterstützung von hkdf-hmac-sha256
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN für die Device Verification das MAC-Verfahren hkdf-hmac-sha256 unterstützen und beim Start der Verification zusätzlich zu hkdf-hmac-sha256.v2 anbieten1. 1 [Client-Server API/#mac-calculation]

### A_25394

- Titel: Anforderung von refresh token durch den TI-M Client
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

Der TI-M Client MUSS bei Aufruf der [Client-Server API] Endpoints /register und /login den Parameter refresh_token mit dem Wert true benutzen.

### A_25458

- Titel: Verwendung von refresh token
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-07

Der TI-M Client MUSS einen nicht mehr gültigen access_token durch Verwendung des refresh_token erneuern.

### A_25399

- Titel: Displaynamen anpassen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-07

Das Editieren des Displayname eines Akteurs in der Rolle "User" DARF NICHT durch den Akteur selbst möglich sein.

### A_25431

- Titel: Eingabebenachrichtigungen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

Eingabebenachrichtigungen MÜSSEN an- und abschaltbar sein und MÜSSEN gemäß Privacy-by-default (Art. 25 Abs. 2 DSGVO) standardmäßig deaktiviert sein.

### A_25436

- Titel: Präsenzanzeige
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

Die Präsenzanzeige MUSS an- und abschaltbar sein und MUSS gemäß Privacy-by-default (Art. 25 Abs. 2 DSGVO) standardmäßig deaktiviert sein.

### A_25433-01

- Titel: Konfiguration von Public Read Receipts
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN dem Nutzer erlauben, das Senden öffentlicher Lesebestätigungen (m.read) an- und abzuschalten.

### A_26220

- Titel: Defaulteinstellung für Public Read Receipts
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN das Senden öffentlicher Lesebestätigungen standardmäßig deaktivieren ("Privacy by Default" gemäß Art. 25 Abs. 2 DSGVO).

### A_26221

- Titel: Private Read Receipts
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN private Lesebestätigungen (m.read.private) versenden, sofern das Senden öffentlicher Lesebestätigungen deaktiviert ist.

### A_25437

- Titel: Erwähnungen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN es ermöglichen, dass über das Eingabefeld andere Raumteilnehmer gemäß [Client-Server API/#user-and-room-mentions] im jeweiligen Chatraum erwähnt werden können. Dazu MUSS der TI-M Client eine entsprechende Nutzerliste anzeigen, sobald der Nutzer ein neues Wort mit "@" startet.

### A_26249

- Titel: Historie von Event Replacements
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN eine leicht erreichbare Funktion zur Anzeige der Änderungshistorie von Nachrichten, die durch m.replace-Relationen ersetzt wurden, anbieten.

### A_26261

- Titel: Eindeutige Darstellung von Event Replacements
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN Nachrichten, die durch m.replace-Relationen ersetzt wurden, optisch eindeutig kennzeichnen, damit dem Nutzer die Ersetzung offensichtlich wird.

### A_25423

- Titel: Retry and Order
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-10

Das unter [Client-Server API/#recommendations-when-sending-messages] beschriebene Verhalten für das Retry und die Order auf Clientseite ist mit MUSS und nicht mit SHOULD zu implementieren.

### A_25514

- Titel: Key-Sharing zwischen Geräten eines Akteurs
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

TI-M Clients MÜSSEN sicherstellen, dass das Key-Sharing zwischen Geräten desselben Akteurs nur verifizierte Geräte umfasst. Geräte, die im Namen eines bestimmten Akteurs angemeldet, aber nicht verifiziert sind, sind vom Key-Sharing ausgeschlossen.

### A_25430

- Titel: Barrierefreiheit
- Verbindlichkeit: SOLL
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-06-10

Hersteller eines TI-M Clients SOLLEN die in [ISO 9241] aufgeführten Qualitätsrichtlinien zur Sicherstellung der Ergonomie interaktiver Systeme und Anforderungen aus der Verordnung zur Schaffung barrierefreier Informationstechnik nach dem Behindertengleichstellungsgesetz (Barrierefreie-Informationstechnik-Verordnung – [BITV 2.0]) beachten.

### A_26193

- Titel: Verbot der Push Rule Actions dont_notify und coalesce
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

Beim Anlegen oder Editieren von Push Rules DÜRFEN TI-M Clients die Actions dont_notify und coalesce NICHT verwenden.

### A_26262

- Titel: Authenticated Media am Client
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-07

TI-M Clients MÜSSEN anstelle der Endpunkte

- GET /_matrix/media/v3/config

- GET /_matrix/media/v3/download/{serverName}/{mediaId}

- GET /_matrix/media/v3/download/{serverName}/{mediaId}/{fileName}

- GET /_matrix/media/v3/thumbnail/{serverName}/{mediaId}

- die äquivalenten authentifizierten Endpunkte GET /_matrix/client/v1/media/config

- GET /_matrix/client/v1/media/download/{serverName}/{mediaId}

- GET /_matrix/client/v1/media/download/{serverName}/{mediaId}/{fileName}

- GET /_matrix/client/v1/media/thumbnail/{serverName}/{mediaId}

verwenden, sofern der Homeserver des angemeldeten Nutzers sie unterstützt.

### A_26268

- Titel: Verwendung des Request Headers für Matrix-ACCESS-TOKEN
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-07

TI-M Clients MÜSSEN ihr access_token (Token-Art: Matrix-ACCESS-TOKEN) ausschließlich im Authorization Request Header senden.

### A_26574

- Titel: Entschlüsseln von Nachrichten nach Wiederanmeldung
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients und Fachdienste MÜSSEN es Akteuren ermöglichen Nachrichten, die gesendet wurden nachdem der Akteur vollständig abgemeldet wurde, nach erneuter Anmeldung zu entschlüsseln.

### A_26575

- Titel: Ablage von Schlüsseln zum Entschlüsseln von Nachrichten nach Wiederanmeldung
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.4 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

TI-M Clients MÜSSEN Schlüsselmaterial, das zum Entschlüsseln von Nachrichten nach Wiederanmeldung benötigt wird, wie in [SSSS] beschrieben speichern.

### A_25483-01

- Titel: TI-M Client User-Agent
- Verbindlichkeit: MUSS
- Kapitel: 3.1.5 Client Identifikation
- Stand: 2025-11-26

Der TI-M Client für Akteure und der Org-Admin-Client MÜSSEN folgende User-Agent-Kennung bei jedem Verbindungsaufbau zum TI-M FD übermitteln: X-TIM-User-Agent: uaPtv, uaPv, uaKue Hinweis: 1) Zur Beschreibung der Datenfelder, siehe [gemSpec_Perf#A_27785]. 2) Im TI-M Client als Web-Anwendung muss der Header nicht explizit gesetzt werden, solange die geforderten Informationen auch anderweitig am TI-M FD korrekt erfasst werden können.

### A_25424

- Titel: Archivierung in Archivsysteme
- Verbindlichkeit: MUSS
- Kapitel: 3.1.6 Archivierung von Gesprächsinhalten
- Stand: 2025-11-10

Der TI-M Client MUSS sicherstellen, dass Chatverläufe aus dem TI-M Client extrahiert werden können, damit diese beispielweise in Archivsysteme überführt werden können. Die gematik macht keine Vorgaben, wie die Archivierung zu gestalten ist, da sowohl die Art der Archivierung als auch die anzubindenden Systeme stark variieren.

### A_25585

- Titel: Verbot von Werbe-Tracking
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client DARF NICHT Werbe-Tracking verwenden.

### A_25587

- Titel: Keine Auswertung durch Dritte
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der datenschutzrechtlich Verantwortliche für die TI-M Clients MUSS die Verarbeitung und Auswertung etwaiger gesammelter Tracking- und/oder Reporting-Daten der TI-M Clients selbst durchführen und DARF die Verarbeitung und Auswertung NICHT von einem Drittanbieter durchführen lassen.

### A_25589

- Titel: Einschränkung der Art übermittelter Informationen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client MUSS, falls er Tracking- und/oder Reporting-Funktionen ohne Einwilligung des Akteurs nutzt, sicherstellen, dass die übermittelten Informationen

- sich nur auf Clientnutzung (von der ersten Interaktion des Nutzers mit dem Client bis zum Schließen des Clients bzw. bis zum Inaktivitätstimeout) beziehen und nicht mit anderen Clientnutzungen des Akteurs verknüpft werden,

- über die unweigerlich anfallenden Verbindungsdaten hinaus weder personenbezogene noch pseudonymisierte personenbezogene Daten enthalten,

- keine nutzerbezogenen IDs oder gerätespezifischen IDs der Nutzergeräte enthalten,

- keinen Rückschluss auf Versicherte, deren Vertreter, Leistungserbringer oder Kostenträger ermöglichen, insbesondere Rückschlüsse anhand des Nutzerverhaltens über die Zeit oder über Clientnutzungen hinweg,

- nicht durch die Verknüpfung mit personenbezogenen Daten aus anderen Quellen de-anonymisiert werden können

### A_25590

- Titel: Information über Tracking und Reporting
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client MUSS, falls er Tracking- und/oder Reporting-Funktionen ohne Einwilligung des Akteurs nutzt, den Akteur über das Tracking und/oder Reporting im TI-M Client in verständlicher und leicht zugänglicher Form sowie in einer klaren und einfachen Sprache informieren, bevor die Informationen erhoben werden.

### A_25591

- Titel: Zufällige Nutzungs-Identifier
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client MUSS, falls er Tracking- und/oder Reporting-Funktionen ohne Einwilligung des Akteurs nutzt, für jede Clientnutzung neue Nutzungs-Identifier zufällig generieren.

### A_25592

- Titel: Neugenerierung zufälliger Nutzungs-Identifier
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der Akteur MUSS jederzeit in der Lage sein, die Neugenerierung von Nutzungs-Identifiern, die vom TI-M Client im Rahmen von Tracking- und/oder Reporting-Funktionen genutzt werden, zu erzwingen.

### A_25593

- Titel: Opt-In für Verknüpfung von Informationen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client MUSS, falls er Tracking- und/oder Reporting-Funktionen mit Verknüpfung der Informationen mehrerer Clientnutzungen implementiert, technisch sicherstellen, dass diese Tracking- und/oder Reporting-Funktionen bei der Installation des TI-M Clients standardmäßig deaktiviert sind und nur nach expliziter Einwilligung durch den Akteur aktiviert werden (Opt-in). Die Ablehnung der Nutzung solcher Funktionen darf die Standardfunktionen des TI-M Clients nicht einschränken. Eine Umgehung des Opt-In unter Verweis auf AGBs oder Nutzungsbedingungen ist nicht zulässig.

### A_25594

- Titel: Zweck von Tracking und Reporting
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Falls der TI-M Client Tracking- und/oder Reporting-Funktionen implementiert, die erst nach expliziter Einwilligung aktiviert werden (Opt-In), MUSS der TI-M Client dem Akteur vor der Einwilligung in die Aktivierung dieser Funktionen in verständlicher und leicht zugänglicher Form sowie in einer klaren und einfachen Sprache folgende Einwilligungsinformationen anzeigen:

- welche Daten durch die Tracking-Funktionen erhoben werden,

- zu welchen Zwecken die Daten erhoben werden,

- welche Informationen durch die Auswertung der erhobenen Daten gewonnen werden und ob Rückschlüsse auf den Gesundheitszustand des Akteurs möglich wären,

- wer die Empfänger der Daten sind,

- wie lange die Daten gespeichert werden.

Unter verständlicher und leicht zugänglicher Form wird explizit eine kurze Erklärung in einfacher und nicht juristischer Sprache verstanden, die direkt im TI-M Client angezeigt wird.

### A_25595-01

- Titel: Deaktivierbarkeit zuvor aktivierten Trackings und Reportings
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2025-03-12

Falls der TI-M Client Tracking- und/oder Reporting-Funktionen implementiert, MÜSSEN diese jederzeit durch den Akteur deaktivierbar sein. Dies betrifft nur die Tracking- und/oder Reporting-Funktionen, die nach expliziter Einwilligung erteilt wurden und nicht die Tracking- und/oder Reporting-Funktionen, die ohne Einwilligung des Akteurs genutzt werden.

### A_26001

- Titel: Information über die Deaktivierbarkeit des Trackings
- Verbindlichkeit: MUSS
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client MUSS den Akteur in klarer und einfacher Sprache über die Möglichkeit der Deaktivierung von Tracking und Reporting informieren.

### A_25596

- Titel: Kein wiederholtes Erfragen der Einwilligung
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.7 Tracking und Reporting
- Stand: 2024-06-10

Der TI-M Client DARF NICHT wiederholt beim Akteur anfragen um diesen durch Belästigung zu einer Einwilligung in die Nutzung von Tracking- und/oder Reporting-Funktionen zu nötigen. Nach einmaliger Ablehnung erfolgt die erneute Anzeige des zugehörigen Dialogs nur auf Veranlassung durch den Akteur.

### A_26077

- Titel: Server-seitiges Schlüssel-Backup
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-06-10

Der TI-M Client MUSS die für die Nutzung des serverseitigen Schlüssel-Backups [Client-Server API/#server-side-key-backups] benötigte Funktionalität implementieren und dem Akteur zur Verwendung anbieten.

### A_25613

- Titel: Hinweis bei passwort-basiertem Schlüssel-Backup
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-06-10

Bietet der TI-M Client für den Schutz von kryptographischem Material (im Rahmen des Schlüssel-Backups) die Verwendung von Passwörtern an, um den Schlüssel für das Schlüssel-Backup zu verschlüsseln, so MUSS er den Nutzer zum Zeitpunkt der Passwortvergabe explizit darauf hinweisen, dass sich das zu vergebene Passwort zwingend von dem Passwort für das Nutzerkonto am Matrix-Homeserver unterscheiden muss, weil sonst die Ende-zu-Ende-Verschlüsselung wenigstens gegenüber dem Homeserver und jenen Akteuren, die diesen kontrollieren, nicht mehr wirksam ist.

### A_25614-01

- Titel: Vorschlag von Passwörtern für das Schlüssel-Backup
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-09-26

Der TI-M Client MUSS dem Nutzer im Rahmen der Passwortvergabe ein Passwort vorschlagen, dessen Entropie mindestens gleichwertig ist zu einer zufälligen Kombination von 14 Zeichen, die sich aus Zahlen, Sonderzeichen, sowie Groß- und Kleinbuchstaben zusammensetzt.

### A_25615

- Titel: Quelle des Zufalls für Vorschläge
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-06-10

Die Quelle für Zufall, die der TI-M Client zum Vorschlagen von Passwörtern verwendet, MUSS wenigstens die Güte haben, wie jene Quellen, die er im Rahmen der Aushandlung von Schlüsselmaterial für die Kommunikation benutzt.

### A_25616

- Titel: Parameter für die passwort-basierte Schlüsselableitung
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-06-10

Bei der passwort-basierten Schlüsselableitung (PBKDF2) im Rahmen des Schlüssel-Backups MUSS der TI-M Client gemäß [OWASP PBKDF2] >= 210.000 Iterationen wählen; die Hash-Funktion ist mit SHA-512 durch die Matrix-Spezifikation vorgegeben.

### A_25618

- Titel: Nutzung von Passphrasen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.8 Schlüssel-Backup
- Stand: 2024-06-10

Schlägt der TI-M Client nicht Passwörter, sondern Passphrasen vor, so MUSS die Länge der Phrasen so weit erhöht werden, dass eine vergleichbare Entropie wie bei der Verwendung von Passwörtern nach A_25614 erreicht wird.

### A_25479

- Titel: Search Token
- Verbindlichkeit: MUSS
- Kapitel: 3.1.9.1 Lesezugriff
- Stand: 2025-11-07

Der TI-M Client MUSS dem Akteur einen search-accesstoken für die Suche im VZD-FHIR-Directory bereitstellen.

### A_25428

- Titel: VZD-FHIR-Directory Inhalte
- Verbindlichkeit: MUSS
- Kapitel: 3.1.9.1 Lesezugriff
- Stand: 2024-06-10

Der TI-M Client MUSS eine Funktion bereitstellen, damit Akteure das VZD-FHIR-Directory nach Ressourcen durchsuchen und die Ergebnisse inklusive Detailinformationen anzeigen können.

### A_25363

- Titel: Testtreiber-Modul
- Verbindlichkeit: MUSS
- Kapitel: 3.1.11 Testtreiber
- Stand: 2025-11-07

Für jeden TI-M Client MUSS für die Zulassung ein Testtreiber Modul bereitgestellt werden, welches die von der gematik vorgegebene Schnittstelle [api-Testtreiber] anbietet.

### A_25360

- Titel: kein Testtreiber in der produktiven Anwendung
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.11 Testtreiber
- Stand: 2025-11-10

Der Einsatz des Testtreiber-Moduls ist auf das Zulassungsverfahren in Test-Apps beschränkt und DARF NICHT in produktiven Wirkbetriebs-Apps genutzt werden.

### A_25361-01

- Titel: Keine Modifikation der Inhalte
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1.11 Testtreiber
- Stand: 2025-11-10

Das Testtreiber-Modul DARF die ausgegebenen Inhalte des TI-M Clients NICHT verfälschen und keine Fachlogik des Clients umsetzen.

### A_26228-01

- Titel: Längenbegrenzung von Annotationen in Reactions
- Verbindlichkeit: MUSS
- Kapitel: 3.2 TI-M FD
- Stand: 2024-12-09

Der TI-M FD MUSS sicherstellen, dass der Wert des Attributes key im Event-Content in Events des Typs m.reaction nur ein Emoji darstellt, sonst MUSS der Request mit dem Response Code 400 und dem Error Code M_BAD_JSON abgewiesen werden.

### A_28590

- Titel: Keine Anfragen zu öffentlichen Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.2 TI-M FD
- Stand: 2025-11-26

Der TI-M FD MUSS GET und POST - Anfragen an den Endpunkt /federation/v1/publicRooms mit HTTP 403 und M_FORBIDDEN ablehnen.

### A_26436

- Titel: Bereitstellung im Internet
- Verbindlichkeit: SOLL
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2024-09-27

Die Schnittstelle I_Registration bzw. das auf der Schnittstelle aufbauende Frontend SOLL für Organisationen, die einen TI-Messenger erwerben wollen, im Internet angeboten werden.

### A_25354

- Titel: Registrierung einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Für die initiale Registrierung einer Organisation, MUSS der TI-Messenger-Anbieter die Identität der Organisation mittels SM(C)-B feststellen.

### A_25357

- Titel: Verfahren zum Nachweis der Identität einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

TI-Messenger-Anbieter MÜSSEN für die Feststellung der Identität einer Organisation im Rahmen deren Registrierung wenigstens eines der beiden folgenden Verfahren unterstützen:

- OpenID Connect-Verfahren mit SM(C)-B

- KIM-Verfahren

### A_25359

- Titel: Authorization Code Flow mit PKCE
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS sicherstellen, dass bei Verwendung des OpenID Connect-Verfahrens der Authorization Code Flow mit PKCE zum Einsatz kommt.

### A_25362

- Titel: Durchführung der PKCE-Challenge
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Bei Verwendung des OpenID Connect-Verfahrens, MUSS der Registrierungs-Dienst den PKCE-Code erzeugen und später den Verifier dieser Challenge zusammen mit dem Authorization Code beim zentralen IDP-Dienst gegen ein ID_TOKEN einlösen.

### A_25364

- Titel: Validierung von ID_TOKEN
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2024-06-10

Der Registrierungs-Dienst MUSS das durch den zentralen IDP-Dienst ausgestellte ID_TOKEN validieren und die darin enthaltene ProfessionOID gegen die in der Tabelle "Tab_PKI_403-x OID-Festlegung Institutionen im X.509-Zertifikat der SMC-B" gelisteten OIDs gemäß [gemSpec_OID] prüfen.

### A_25365

- Titel: Registrierung am IDP
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Registrierungs-Dienste MÜSSEN am zentralen IDP-Dienst gemäß [gemSpec_IDP_FD] registriert sein und den von diesem IDP-Dienst ausgestellten ID_TOKEN vertrauen.

### A_25366

- Titel: Claims in ID_TOKEN für Organisationen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Der Anbieter des TI-Messengers MUSS über einen organisatorischen Prozess beim zentralen IDP-Dienst folgende Claims für ID_TOKEN, die auf Basis der Authentisierung mittels SM(C)-B ausgestellt werden, vereinbaren:

- ProfessionOID

- idNummer

- organizationName

- acr

- aud

Die ProfessionOID gibt an, um welche Art von Institution es sich handelt. Die idNummer beinhaltet die Telematik-ID für Institutionen des Gesundheitswesens.

### A_25369

- Titel: Prüfung der KIM-Adresse
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Bietet der TI-Messenger-Anbieter das KIM-Verfahren an und entscheidet sich die Organisation, deren Identität festgestellt werden soll, dieses Verfahren zu nutzen, MUSS der TI-Messenger-Anbieter die ProfessionOID sowie die TelematikID für die von der Organisation mitgeteilte KIM-Adresse durch Abfrage am LDAP-VZD ermitteln und die ProfessionOID gegen die in der Tabelle "Tab_PKI_403-x OID-Festlegung Institutionen im X.509-Zertifikat der SMC-B" gelisteten OIDs gemäß [gemSpec_OID] prüfen.

### A_25373

- Titel: Versand der KIM-Nachricht nach erfolgreicher Prüfung
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

War die Prüfung der KIM-Adresse hinsichtlich zugehöriger ProfessionOID und TelematikID, welche im Rahmen des KIM-Verfahrens durchgeführt wird, erfolgreich, MUSS der TI-Messenger-Anbieter eine KIM-Nachricht an die angegebene KIM-Adresse senden, welche eine URL enthält, die zurück in den Registrierungsprozess leitet.

### A_25374

- Titel: Information zum Zweck der KIM-Nachricht
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Versendet der TI-Messenger-Anbieter im Rahmen des KIM-Verfahrens eine KIM-Nachricht zur Fortführung des Registrierungsprozesses, MUSS er den Registrierenden über den Versand der KIM-Nachricht informieren und ihn dazu auffordern den Anweisungen innerhalb der KIM-Nachricht zu folgen.

### A_25377

- Titel: Verifikation des Registrierenden
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Um sicherzustellen, dass derjenige, der die KIM-Nachricht empfängt und die enthaltene URL aufruft auch der Registrierende ist, MUSS der Registrierungs-Dienst in dem Prozessschritt, der zum Versand der KIM-Nachricht führt, einen zufälligen sechsstelligen Code anzeigen, welcher innerhalb einer Eingabemaske nach Aufruf der URL vom Registrierenden einzugeben ist.

### A_25375

- Titel: Form der KIM-Nachricht
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Die vom TI-Messenger-Anbieter versendete KIM-Nachricht zur Fortführung des Registrierungsprozesses MUSS kenntlich machen, dass es sich hierbei um eine Authentifizierungsmail handelt und das E-Mail-Header Element X-KIM-Dienstkennung: Auth;Verification;V1.0 enthalten.

### A_25376

- Titel: Form der URL innerhalb der KIM-Nachricht
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 Authentisierung einer Organisation
- Stand: 2025-10-10

Um das Erraten der URL zu verhindern, MUSS der TI-Messenger-Anbieter sicherstellen, dass die URL innerhalb der KIM-Nachricht, die den Registrierenden zurück in den Registrierungsprozess führt, aus dem FQDN des Registrierungs-Dienstes und einer eindeutigen ID (UUID) gemäß [RFC4122] besteht.

### A_25309

- Titel: Authentisierung mittels SM(C)-B
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.2 Anlegen des Administrations-Accounts
- Stand: 2025-10-10

Für Akteure in der Rolle "Org-Admin" MUSS der Registrierungs-Dienst sicherstellen, dass mindestens eine Authentisierung mittels SM(C)-B unterstützt wird.

### A_25370

- Titel: Anlegen eines Org-Admin-Kontos
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.2 Anlegen des Administrations-Accounts
- Stand: 2025-10-10

Konnte die Identität einer sich registrierenden Organisation bestätigt werden, MUSS der Registrierungs-Dienst des TI-Messenger-Anbieters ein Org-Admin-Konto für diese Organisation anlegen und in diesem Konto die ProfessionOID sowie die TelematikID der Organisation für den Org-Admin unveränderlich speichern.

### A_25356

- Titel: Registrierung von TI-M Diensten
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.2 Anlegen des Administrations-Accounts
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS sicherstellen, dass Registrierungen von TI-M Diensten nur durch einen authentifizierten Org-Admin durchgeführt werden können und auch nur für die jeweilige Organisation, der er - der Org-Admin - gemäß initialer Registrierung der Organisation angehört.

### A_25628-01

- Titel: Bereitstellung von Messenger-Services
- Verbindlichkeit: SOLL
- Kapitel: 3.2.1.1.2 Anlegen des Administrations-Accounts
- Stand: 2024-12-09

Der Org-Admin SOLL über das Frontend des Registrierungs-Dienstes neue Messenger-Services anlegen und diesen Domains zuweisen können.

### A_25708

- Titel: I_Admin Zugriff
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.2 I_Admin
- Stand: 2024-09-26

Der Registrierung-Dienst MUSS sicherstellen, dass ein Akteur in der Rolle "Org-Admin" über die Schnittstelle I_Admin nur Zugriff auf die Messenger-Services erhält, die er sich über den Anwendungsfall AF_10060-03 - Bereitstellung eines Messenger-Service für eine Organisation.

### A_25607

- Titel: I_internVerification
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.3.1 Bereitstellung und Aktualisierung der Föderationsliste
- Stand: 2024-08-01

Der Registierungs-Dienst MUSS den Messenger-Proxies eine Schnittstelle für die Bereitstellung der Föderationsliste zur Verfügung stellen.

### A_25625

- Titel: Registrierungs-Dienst VZD Provider Login
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.4 OAuth / Auth-Service
- Stand: 2024-06-10

Der Registrierungs-Dienst MUSS die 2-stufige Anmeldung am VZD-FHIR-Directory für die tim-provider-services Schnittstelle unterstützen.

### A_25626

- Titel: TI-M Provider Services
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.5 I_VZD_TIM_Provider_Services
- Stand: 2024-06-10

Der Registrierungs-Dienst MUSS die an der Schnittstelle I_VZD_TIM_Provider_Services angebotenen Funktionen, den Messenger-Proxies und dem Frontend des Registrierungs-Dienstes zur Verfügung stellen.

### A_25378-01

- Titel: Forward- und Reverse-Proxy
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.2 Messenger-Proxy
- Stand: 2025-11-26

Alle ein- und ausgehende Kommunikation des Matrix Homeservers MUSS über den eigenen Messenger-Proxy erfolgen.

### A_25539

- Titel: Userinfo für VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.2.1 Ausnahmeregeln definieren
- Stand: 2024-09-26

Der Messenger-Proxy MUSS dem VZD-FHIR-Directory Zugriff auf den Endpunkt /_matrix/federation/v1/openid/userinfo der Matrix-Homeserver ermöglichen.

### A_25632

- Titel: Signatur der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.2.2 Föderationslistensignatur
- Stand: 2024-06-10

Der Messenger-Proxy MUSS zur Prüfung der Signatur der Föderationsliste das im Signatur-Header enthaltene Signaturzertifikat (öffentliche Schlüssel) und das X.509-Root-CA Zertifikat der TI verwenden.

### A_25635

- Titel: OCSP-Responder
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.2.2 Föderationslistensignatur
- Stand: 2024-06-10

Die Gültigkeit des Signaturzertifikates MUSS mit Hilfe des [OCSP-Responder] validiert werden.

### A_25634

- Titel: Zertifikatsaktualisierung
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.2.2 Föderationslistensignatur
- Stand: 2024-06-10

Der Messenger-Proxy MUSS wöchentlich prüfen, ob neue X.509-Root-CA-Versionen existieren und Cross-Zertifikate verfügbar sind. Ist dies der Fall, MUSS der Messenger-Proxy diese neuen Root-Versionen in seinen Truststore importieren.

### A_25530

- Titel: Client-Server API
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.1 Matrix Spezifikation
- Stand: 2024-06-10

TI-M FD MÜSSEN sicherstellen, dass die Matrix-Homeserver die [Client-Server API] umsetzen.

### A_25344

- Titel: Server-Server API
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.1 Matrix Spezifikation
- Stand: 2024-06-10

TI-M FD MÜSSEN sicherstellen, dass die Matrix-Homeserver die [Server-Server API] umsetzen.

### A_25531

- Titel: Appendices TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.1 Matrix Spezifikation
- Stand: 2024-06-10

TI-M FD MÜSSEN sicherstellen, dass die Matrix-Homeserver [Matrix Appendices] umsetzen.

### A_26191

- Titel: Verbot des Ausstellens von Login-Tokens
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS jedes Request zum Endpunkt /login/get_token1 mit einer HTTP 400/404 Response beantworten, ohne ein Token auszustellen. 1 [Client-Server API/#post_matrixclientv1loginget_token]

### A_26243

- Titel: Verbot von Guest Accounts
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS das Registrieren von Gastzugängen unterbinden, indem er Requests zum Endpunkt /register1 mit dem Queryparameter kind=guest mit einer HTTP 403 Response beantwortet ohne ein Access Token auszustellen. 1 [Client-Server API/#post_matrixclientv3register]

### A_25393

- Titel: Ausgabe von access token durch den TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-06-10

Der TI-M FD MUSS die Komponente Matrix-Homeserver so implementieren, dass bei erfolgreichem Aufruf der [Client-Server API] Endpoints /login und /register neue access token und refresh token ausgegeben werden.

### A_25352

- Titel: Gültigkeitsdauer von access token des TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-06-10

Der TI-M FD MUSS die Komponente Matrix-Homeserver so implementieren, dass vom Matrix-Homeserver ausgestellte access token eine Gültigkeitsdauer von max. 24 Stunden haben.

### A_25353

- Titel: Gültigkeitsdauer von refresh token des TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-06-10

Der TI-M FD MUSS die Komponente Matrix-Homeserver so implementieren, dass vom Matrix-Homeserver ausgestellte refresh token eine Gültigkeitsdauer von max. 6 Monaten haben.

### A_26210

- Titel: Verpflichtende Unterstützung von Modulen durch TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS Client-Module aus 3.1.3.1 Umdefinition der Module, die den Anforderungs-Level MUSS, SOLL oder KANN tragen, verpflichtend unterstützen.

### A_26224

- Titel: Abruf einzelner öffentlicher Schlüssel durch andere Fachdienste
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS die folgenden Endpunkte zum Abruf öffentlicher Schlüssel durch andere Fachdienste anbieten:

- GET /_matrix/key/v2/server/{keyId}

- GET /_matrix/key/v2/query/{serverName}/{keyId}

Das Response-Schema dieser Endpunkte MUSS identisch zu den gleichnamigen Endpunkten ohne {keyId} Pfadkomponente sein.

### A_26226

- Titel: Verbot des Abrufes einzelner öffentlicher Schlüssel
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst DARF die Endpunkte /_matrix/key/v2/server/{keyId} und /_matrix/key/v2/query/{serverName}/{keyId} NICHT aufrufen.

### A_26263

- Titel: Unauthenticated Media
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst DARF den Download von Medien über die nicht authentifizierten Endpunkte

- GET /_matrix/media/v3/download/{serverName}/{mediaId}

- GET /_matrix/media/v3/download/{serverName}/{mediaId}/{fileName}

- GET /_matrix/media/v3/thumbnail/{serverName}/{mediaId}

NICHT durch einen Freeze1 einschränken. 1 [Client-Server API/#content-repo-client-behaviour]

### A_26344

- Titel: Verbot von URL-Previews
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS Requests zu folgenden Endpunkten mit einer HTTP 404 Response ablehnen ohne die übergebene URL aufzurufen:

- GET /_matrix/media/v3/preview_url

- GET /_matrix/client/v1/media/preview_url

### A_26265

- Titel: TI-M FD Org-Admin Support
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS den Endpunkt /.well-known/matrix/support bereitstellen um dort Kontaktmöglichkeiten zum Org-Admin hinterlegen zu können.

### A_26266-01

- Titel: TI-M Anbieter Org-Admin Support
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2025-11-26

Der TI-M Anbieter MUSS am Endpunkt /.well-known/matrix/support Kontaktinformationen zum Org-Admin hinterlegen.

### A_26289

- Titel: Authentisierung von Profilabfragen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS nicht authentisierte Requests zu den folgenden Endpunkten mit einer HTTP 401 Response ablehnen:

- GET /_matrix/client/v3/profile/{userId}

- GET /_matrix/client/v3/profile/{userId}/avatar_url

- GET /_matrix/client/v3/profile/{userId}/displayname

### A_26374

- Titel: Profilabfragen bei gemeinsamen Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS Profilabfragen über die folgenden Endpunkte erlauben, sofern der anfragende und der angefragte Nutzer gemeinsame Räume haben:

- GET /_matrix/client/v3/profile/{userId}

- GET /_matrix/client/v3/profile/{userId}/avatar_url

- GET /_matrix/client/v3/profile/{userId}/displayname

### A_26330

- Titel: Authentisierung von Versionsabfragen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2025-11-26

Der Matrix Homeserver MUSS ausgehende Requests zum Endpunkt /_matrix/federation/v1/version¹ gemäß [Server-Server API/#request-authentication] authentisieren.

### A_26331

- Titel: Ablehnung nicht authentisierter Versionsabfragen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3.2 Ergänzungen zur Matrix Spezifikation
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS nicht authentisierte Requests zum Endpunkt /_matrix/federation/v1/version¹ mit einer HTTP 401 Response ablehnen. ¹ [Server-Server API/#get_matrixfederationv1version]

### A_25299

- Titel: Flächendeckende Verwendung von TLS
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Sämtliche Kommunikation zwischen Komponenten des TI-M Dienstes MUSS TLS-verschlüsselt erfolgen, sofern die Kommunikation die Grenzen einer virtuellen/physischen Maschine überschreitet.

### A_25303

- Titel: Mindestens serverseitiges TLS
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Im Rahmen der Kommunikation per TLS MUSS mindestens serverseitiges TLS verwendet werden.

### A_25301

- Titel: Authentifizierung von Clients
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Server MÜSSEN Clients authentifizieren, bevor Ihnen - den Clients - Zugriff auf Ressourcen gewährt wird, die nicht frei zur Verfügung stehen.

### A_25302

- Titel: Art der Client-Authentifizierung
- Verbindlichkeit: SOLL
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Clients SOLLEN sich gegenüber Servern per TLS-Client-Zertifikat oder einem Verfahren mit vergleichbarem Sicherheitsniveau authentisieren.

### A_25311

- Titel: Minimale Qualität von Passwörtern
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Der Anbieter des TI-M FD MUSS Vorgaben zur minimalen Qualität von Passwörtern entsprechend [BSI ORP.4] A.22 machen und die Einhaltung dieser Vorgaben an allen Stellen gewährleisten, an denen Passwörter im Rahmen der Konfiguration festzulegen sind.

### A_25312

- Titel: Instruktion über Einhaltung von Vorgaben zu Passwörtern
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Der Anbieter MUSS die Organisation, welche den TI-Messenger Dienst von ihm bezieht, über die Notwendigkeit der Einhaltung der Vorgaben aus [BSI ORP.4] A8 instruieren. Diese beinhalten sicherheitsrelevante Anforderungen hinsichtlich der Nutzung und des Umgangs mit Passwörtern, richten sich jedoch an den operativen Betrieb durch die Leistungserbringerinstitution bzw. den Kostenträger, der vom Anbieter nicht kontrolliert werden kann.

### A_25313

- Titel: Zwangsabmeldung und Sperrung von Akteuren
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Wird ein Akteur in der Rolle "User" des TI-M Dienstes einer Organisation durch einen Akteur in der Rolle "Org-Admin" der Organisation gesperrt oder seine aktive Sitzung beendet - das heißt, er wird zwangsweise ausgeloggt -, so MUSS der TI-M FD die Weiterleitung von Nachrichten, die an diesen Akteur in der Rolle "User" gesendet werden oder von diesem gesendet werden, mit sofortiger Wirkung einstellen.

### A_25314

- Titel: Einbringung kryptographischen Materials zur Authentisierung gegen das VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

TI-Messenger-Anbieter MÜSSEN sicherstellen, dass kryptographisches Material zur Authentisierung gegen das VZD-FHIR-Directory sicher eingebracht wird. Zum Nachweis der Umsetzung ist eine Prüfung des Prozesses zur Einbringung des kryptografischen Materials erforderlich. Die Prüfung umfasst die Beschreibung und Durchführung des Prozesses. Eine Auditierung der Umsetzung ist optional.

### A_25315

- Titel: Explizites Verbot von Profiling für TI-Messenger-Hersteller
- Verbindlichkeit: DARF NICHT
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-06-10

TI-Messenger-Hersteller DÜRFEN NICHT Daten zu Profilingzwecken sammeln. Dies betrifft insbesondere eine Überwachung, welche Akteure mit welchen anderen Akteuren kommunizieren.

### A_25316

- Titel: Explizites Verbot von Profiling für TI-Messenger-Anbieter
- Verbindlichkeit: DARF NICHT
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

TI-Messenger-Anbieter DÜRFEN NICHT Daten zu Profilingzwecken sammeln. Dies betrifft insbesondere eine Überwachung, welche Akteure mit welchen anderen Akteuren kommunizieren.

### A_25317

- Titel: Protokollierung zum Zwecke der Fehler- bzw. Störungsbehebung
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

Falls im TI-M FD eine Protokollierung zum Zwecke der Fehler- bzw. Störungsbehebung erfolgt, MUSS der Fachdienst unter Berücksichtigung des Art. 25 Abs. 2 DSGVO sicherstellen, dass in den Protokolldaten entsprechend dem Datenschutzgrundsatz nach Art. 5 DSGVO nur personenbezogene Daten in der Art und dem Umfang enthalten sind, wie sie zur Behebung erforderlich sind und dass die erzeugten Protokolldaten im Fachdienst nach der Behebung unverzüglich gelöscht werden. Sofern andere gesetzliche Grundlagen wie §331 SGB V nicht überwiegen, sind hierzu nur anonymisierte Daten zu protokollieren.

### A_25327

- Titel: Sicherheitsrisiken von Software-Bibliotheken minimieren
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-06-10

TI-M FD-Hersteller MÜSSEN Maßnahmen umsetzen, um die Auswirkung von unentdeckten Schwachstellen in benutzten Software-Bibliotheken zu minimieren.

### A_25328

- Titel: Wirksamkeit von Maßnahmen zur Minimierung von Sicherheitsrisiken
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-06-10

Die zur Minimierung der Auswirkungen von unentdeckten Schwachstellen in benutzten Software-Bibliotheken umgesetzten Maßnahmen MÜSSEN wenigstens die gleiche Wirksamkeit aufweisen, wie die Kapselung gemäß [OWASP Proactive Control#C2 Punkt 4].

### A_25333

- Titel: Abweichungen vom Matrix-Standard
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-06-10

TI-M FD-Hersteller MÜSSEN sämtliche nicht in der TI-Messenger-Spezifikation beschriebenen Abweichungen vom Matrix-Protokoll oder den MUST- oder SHOULD-Empfehlungen des Matrix-Protokolls dokumentieren und begründen.

### A_25334

- Titel: Interoperabilität von Zusatzfunktionen für den TI-M FD
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-06-10

TI-M FD-Hersteller MÜSSEN sicherstellen, dass alle implementierten Funktionen, die über den gewöhnlichen Funktionsumfang einer TI-Messenger-Komponente hinausgehen, die Sicherheit des Produkts nicht gefährden und die Interoperabilität mit anderen TI-Messenger-Produkten gewährleisten.

### A_25342

- Titel: Einsatz geschulter Administratoren
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

TI-Messenger-Anbieter MÜSSEN als Administratoren Personal einsetzen, welches für die damit verbundenen Aufgaben und Themen der Informationssicherheit geschult und sensibilisiert wurden.

### A_25343

- Titel: Berechtigung von Administratoren
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2025-10-10

TI-Messenger-Anbieter MÜSSEN technisch sicherstellen, dass nur die berechtigten Administratoren administrativen Zugriff auf die zu verwaltenden Messenger-Services haben.

### A_25556

- Titel: Test des TI-M Clients gegen die Referenzimplementierung
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2025-11-07

Der TI-M Client MUSS gegen die Referenzimplementierung erfolgreich getestet werden. Die Testergebnisse sind der gematik vorzulegen.

### A_25623

- Titel: Test des TI-M FD gegen die Referenzimplementierung
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2024-06-10

Der Hersteller des TI-M FD MUSS den Fachdienst gegen die Referenzimplementierung erfolgreich testen. Die Testergebnisse sind der gematik vorzulegen.

### A_25619

- Titel: TI-Messenger Instanzen
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS eine Referenzinstanz und mindestens eine Testinstanz des TI-M FD und TI-M Clients bereitstellen und betreiben.

### A_25620

- Titel: Nutzung der Referenz- und Testinstanzen
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS die verschiedenen Benutzer der Referenzinstanz und der Testinstanz koordinieren (z. B. Verwaltung eines Test-/Nutzungsplans).

### A_25621

- Titel: Weitere Testinstanzen
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2025-10-10

Bei Bedarf (Entwicklung verschiedener Versionen, hoher Auslastung durch andere Hersteller oder durch die gematik) MUSS der TI-Messenger-Anbieter auch mehrere Testinstanzen mit der gleichen oder mit verschiedene Versionen bereitstellen und betreiben.

### A_25622

- Titel: Umsetzung des Testkonzepts
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Test
- Stand: 2025-02-05

Die TI-Messenger Hersteller MÜSSEN sicherstellen, dass das Testkonzept [gematik Testkonzept] vollständig umgesetzt wird.

### A_25250

- Titel: TI-Messenger Anbieter - Produktverantwortung (Basis)
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Der TI-Messenger Anbieter MUSS mindestens einen:

- TI-Messenger Fachdienst

anbieten.

### A_26219

- Titel: TI-M Anbieter Monitoring
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS das Service Monitoring der gematik technisch-organisatorisch unterstützen.

### A_25379

- Titel: TI-M Gültigkeitsprüfung der Organisation am VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2024-06-10

Der TI-M FD MUSS mindestens alle 24 Stunden, für alle bei ihm registrierten Organisationen mit einem Messenger-Service, prüfen, ob diese im VZD-FHIR-Directory als "active" (Organization.active) eingetragen sind.

### A_25380

- Titel: TI-M Information bei ausgetragener Organisation am VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Wenn die Organisation nicht mehr im VZD-FHIR-Directory "active" (Organization.active) ist, MUSS der TI-Messenger-Anbieter diese darüber informieren.

### A_25381

- Titel: TI-M Sperrung der Organisation mit ungültigem SM-B bzw. ungültiger SMC-B
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Wenn die Organisation länger als 30 Kalendertage nicht im VZD-FHIR-Directory "active" (Organization.active) ist, MUSS der TI-Messenger-Anbieter die Domäne dieses Messenger-Service aus der Föderation löschen (siehe FHIR-VZD: I_VZD_TIM_Provider_Services, DELETE /federation/{domain}). Dann DARF erst nach erneuter Authentifizierung per SM(C)-B der Dienst wieder genutzt werden, siehe AF_10103.

### A_26095

- Titel: logische Trennung Messenger-Services
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Werden durch einen TI-Messenger-Anbieter mehrere Domains in einem gemeinsamen Messenger-Service betrieben, so MUSS die logische Trennung der Matrix-Domains sichergestellt werden. Hinweis: Die Anforderungen A_25381 & A_25382 erfordern die Zuordnung einer Organisation zu einer Domain, um einer Organisation die Teilnahme an der Föderation zu entziehen.

### A_25382

- Titel: TI-M kontrollierte Außerbetriebnahme
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2024-06-10

Wenn z. B. das Vertragsverhältnis zwischen Kunde und TI-Messenger-Anbieter ausläuft, so MUSS der TI-Messenger-Anbieter die dazugehörige Domäne dieses Messenger-Service aus der Föderation löschen (siehe FHIR-VZD: I_VZD_TIM_Provider_Services, DELETE /federation/{domain}) und den Messenger-Service abschalten, so dass dieser nicht mehr erreicht werden kann.

### A_23658-01

- Titel: Produktnachweise im Rahmen der kontrollierten Inbetriebnahme
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-22

Das Produkt MUSS die Vorgaben zur Funktionalität, Sicherheit und Interoperabilität entsprechend des jeweiligen Produkttypsteckbriefs in der Produktivumgebung erfüllen. Die Nachweise dafür MÜSSEN entsprechend und im Rahmen des Konzepts zur kontrollierten Inbetriebnahme erbracht werden.

### A_26247

- Titel: SRV Records
- Verbindlichkeit: MUSS
- Kapitel: 4.3 Betrieb
- Stand: 2025-10-10

Verwendet ein TI-M Fachdienst Anbieter für die Auffindbarkeit seines Homeservers DNS-SRV-Einträge, so MUSS er neben einem Eintrag zum Servicenamen _matrix-fed auch einen Eintrag zum Servicenamen _matrix einpflegen.

### A_25383

- Titel: TI-M Client Anbietersupport
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2025-10-10

Der TI-Messenger-Anbieter MUSS seine Nutzer bzw. die Akteure dabei unterstützen, einen sicheren und funktionalen Betrieb der TI-M Clients zu ermöglichen.

### A_25548

- Titel: Information über Updates für den Client
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2024-06-10

Hersteller des TI-M Client MÜSSEN sicherstellen, dass Akteure über die Veröffentlichung von Updates für ihre TI-M Clients informiert werden, bspw. durch Mitteilung innerhalb und mittels des TI-M Clients.

### A_25549

- Titel: Information über Notwendigkeit von Sicherheitsupdates
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2024-06-10

Hersteller des TI-M Clients MÜSSEN sicherstellen, dass Akteure geeignet über die Notwendigkeit der Installation sicherheitskritischer Updates informiert werden, um den TI-M Client weiterhin nutzen zu können.

### A_25550

- Titel: Sperrung von Clients ohne Sicherheitsupdates
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2024-06-10

TI-M Client-Hersteller MÜSSEN sicherstellen, dass nach einer geeigneten Frist eine weitere Nutzung des TI-M Clients ohne vorheriges Sicherheitsupdate nicht möglich ist. Hierzu genügt eine client-seitige Sperre anstatt eines Nachweises gegenüber dem Matrix-Homeserver.

### A_25551

- Titel: Fähigkeit zum Update im gesperrten Zustand
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2025-04-03

Ist ein TI-M Client wegen ausgebliebener Installation von Sicherheitsupdates nicht mehr für die Kommunikation nutzbar, MUSS die Möglichkeit der Installation von Updates weiterhin gegeben sein.

### A_25552

- Titel: Information und Nachweis der Eignung
- Verbindlichkeit: MUSS
- Kapitel: 4.3.1 TI-M Client
- Stand: 2024-06-10

Der Hersteller des TI-M Clients MUSS die gematik bei Veröffentlichung einer neuen Produktversion informieren und eine Erklärung zur sicherheitstechnischen Eignung liefern.

### A_25565

- Titel: Explizites Verbot von Profiling für TI-M Clients
- Verbindlichkeit: DARF NICHT
- Kapitel: 4.3.1 TI-M Client
- Stand: 2024-06-10

TI-M Client-Hersteller und -Anbieter DÜRFEN NICHT Daten zu Profiling-Zwecken sammeln. Dies betrifft insbesondere eine Überwachung welche Akteure mit welchen anderen Akteuren kommunizieren.

### A_25582

- Titel: Vertrauenswürdige Bezugsquellen für den TI-M Client
- Verbindlichkeit: MUSS
- Kapitel: 4.4.1 Rechte und Pflichten des Herstellers
- Stand: 2024-06-10

Der Hersteller eines TI-M Clients MUSS Akteure über die vertrauenswürdigen Quellen informieren, von denen Akteure den TI-M Client beziehen können und wie sie die Vertrauenswürdigkeit der Quelle erkennen können.

### A_25583

- Titel: Möglichkeit der Authentizitätsprüfung
- Verbindlichkeit: MUSS
- Kapitel: 4.4.1 Rechte und Pflichten des Herstellers
- Stand: 2024-06-10

Der Hersteller MUSS sicherstellen, dass der Akteur bei Erstbezug eines TI-M Clients die Authentizität der vertrauenswürdigen Bezugsquelle verifizieren kann.

### AF_10103-02

- Titel: Authentisieren einer Organisation am TI-M Dienst
- Verbindlichkeit: MUSS
- Kapitel: 5.1.1 Authentisieren einer Organisation
- Stand: 2024-11-13

Mit diesem Anwendungsfall authentisiert ein Akteur, in der Rolle "Org-Admin", seine Organisation bei einem TI-Messenger-Anbieter. Für die Authentisierung einer Organisation stellt der TI-M FD eine Schnittstelle an seinem Registrierungs-Dienst bereit. Diese wird über das Frontend des Registrierungs-Dienstes für die Authentisierung verwendet. Die Authentisierung der Organisation erfolgt individuell und nutzungsabhängig durch einen Akteur in der Rolle "Org-Admin". Im Rahmen der Authentifizierung MUSS der Besitz einer gültigen SM(C)-B nachgewiesen werden, da nur Organisationen des Gesundheitswesens berechtigt sind einen Messenger-Service zu erhalten. Als Nachweis ist eines der folgenden Verfahren zu verwenden:

- Verfahren 1: bei der Authentisierung am zentralen IDP-Dienst eine freigeschaltete SM(C)-B verwendet werden oder

- Verfahren 2: eine KIM-Nachricht an die Adresse der Organisation mit der freigeschalteten SM(C)-B gesendet werden.

Als Nachweis zur Prüfung auf eine gültige Organisation ist vom Registrierungs-Dienst in beiden Verfahren zu prüfen, ob die ProfessionOID zu einer Organisation des Gesundheitswesens gehört. Bei erfolgreicher Verifizierung der Organisation wird ein Administrator-Account für die Organisation am Registrierungs-Dienst angelegt. Dies ermöglicht es einem Administrator Messenger-Services zu registrieren und seiner Organisation am TI-M Dienst teilzunehmen. Tabelle 4: Tabelle : AF - Authentisieren einer Organisation am TI-M Dienst

| AF_10103 | Authentisieren einer Organisation am TI-M Dienst

| Akteur | Beauftragter Mitarbeiter einer Organisation in der Rolle "Org-Admin"

| Auslöser | Eine Organisation des deutschen Gesundheitswesens möchte am TI-M Dienst teilnehmen und benötigt die Berechtigung einen Messenger-Service zu registrieren.

| Komponenten | Frontend des Registrierungs-Dienstes, Authenticator (Optional bei Verfahren 2), Konnektor oder Basis-Consumer, eHealth Kartenterminal mit gesteckter SMC-B oder HSM-B (SM-B im HSM), Registrierungs-Dienst, zentraler IDP-Dienst (Optional bei Verfahren 2) KIM-Clientmodul und Mailclient (Optional bei Verfahren 1)

| Vorbedingung | Der Akteur kann über ein Frontend auf den Registrierungs-Dienst zugreifen. Verifizierung der Organisation: Verfahren 1: Der Registrierungs-Dienst ist beim zentralen IDP-Dienst registriert. Auf dem Endgerät des Benutzers ist eine Authenticator Anwendung installiert, über die eine Challenge vom IDP-Dienst mit Hilfe einer SM(C)-B signiert wird. Verfahren 2: Der Anbieter des TI-Messenger verfügt über eine SMC-B Org und eine KIM-Adresse sowie ein eHealth Kartenterminal und einen Konnektor mit TI-Zugang. Der Akteur verfügt über eine SM(C)-B und eine KIM-Adresse sowie ein eHealth Kartenterminal und einen Konnektor mit TI-Zugang oder alternativ über einen Basis-Consumer. Die verwendete SM(C)-B ist freigeschaltet.

| Eingangsdaten | Identität der Organisation, SM(C)-B, Alternativ KIM-Adresse

| Ergebnis | Die Organisation wurde am Registrierungs-Dienst des TI-M FD verifiziert und ein Administrator Account für die Organisation wurde erfolgreich am Registrierungs-Dienst angelegt.

| Ausgangsdaten | Admin-Account, Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Für die Authentisierung einer Organisation wird in der Laufzeitsicht der zentrale IDP-Dienst der TI verwendet. Abbildung 8: Laufzeitsicht - Authentisieren einer Organisation am TI-M Dienst

### A_25805

- Titel: AF_10103 - Organisation wurde erfolgreich verifiziert
- Verbindlichkeit: MUSS
- Kapitel: 5.1.1 Authentisieren einer Organisation
- Stand: 2024-11-15

Die im ID_TOKEN enthaltene ProfessionOID MUSS in der in [gemSpec_OID] in der Tabelle "Tab_PKI_403-x OID-Festlegung Institutionen im X.509-Zertifikat der SMC-B" gelisteten OIDs vorhanden sein.

### A_25806

- Titel: AF_10103 - ID-Token wurde geprüft
- Verbindlichkeit: MUSS
- Kapitel: 5.1.1 Authentisieren einer Organisation
- Stand: 2024-11-15

Die Signatur des vom IDP-Dienst ausgestellten ID_TOKEN MUSS geprüft werden.

### AF_10060-03

- Titel: Bereitstellung eines Messenger-Service für eine Organisation
- Verbindlichkeit: SOLL
- Kapitel: 5.1.2 Bereitstellung eines Messenger-Service für eine Organisation
- Stand: 2025-10-10

Mit diesem Anwendungsfall wird einer zuvor am Registrierungs-Dienst authentifizierten Organisation ein Messenger-Service für diese Organisation durch einen Akteur in der Rolle "Org-Admin" bereitgestellt. Die Beantragung zur Bereitstellung eines Messenger-Service wird durch den Akteur in der Rolle "Org-Admin" am Frontend des Registrierungs-Dienstes vorgenommen. Dieser muss sich zuvor mit dem Admin-Account der Organisation am Registrierungs-Dienst anmelden. Für eine zeitnahe Adaption des TI-M Dienstes muss eine schnelle Bereitstellung von Messenger-Services gewährleistet sein. TI-Messenger-Anbieter sind verpflichtet, Prozesse zu etablieren, damit Messenger-Services für Organisationen schnell und ggf. automatisiert bereitgestellt werden können. Nach erfolgreicher Bereitstellung eines Messenger-Service wird dieser in die Föderation des TI-M Dienstes aufgenommen. Werden mehrere Messenger-Services für eine Organisation benötigt kann dieser Anwendungsfall mehrfach ausgeführt werden.

Tabelle 5: AF - Bereitstellung eines Messenger-Service für eine Organisation

| AF_10060 | Bereitstellung eines Messenger-Service für eine Organisation

| Akteur | Beauftragter Mitarbeiter einer Organisation in der Rolle "Org-Admin"

| Auslöser | Eine Organisation des deutschen Gesundheitswesen möchte am TI-M Dienst teilnehmen und benötigt die Bereitstellung eines oder mehrerer Messenger-Services.

| Komponenten | Frontend des Registrierungs-Dienstes Registrierungs-Dienst VZD-FHIR-Directory Messenger-Service

| Vorbedingung | Es besteht ein Vertragsverhältnis mit einem TI-Messenger-Anbieter. Der Akteur verfügt über ein Frontend des Registrierungs-Dienstes für die Kommunikation mit dem Registrierungs-Dienst. Das verwendete Frontend des Registrierungs-Dienstes ist beim zentralen IDP-Dienst registriert. Die Organisation ist erfolgreich beim Registrierungs-Dienst authentifiziert und ein Admin-Account ist vorhanden. Der Registrierungs-Dienst kann sich beim VZD-FHIR-Directory Server für Schreibzugriffe mit OAuth2 authentisieren.

| Eingangsdaten | Admin-Account

| Ergebnis | Der Messenger-Service für die Organisation wurde für die übergebene Domain erstellt. Die Domain des neuen Messenger-Services wurde in die Föderationsliste im VZD-FHIR-Directory eingetragen.

| Ausgangsdaten | Neuer Messenger-Service für die Organisation, Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Für den Anwendungsfall wird die erfolgreiche Authentifizierung der Organisation mit Hilfe des Anwendungsfalls AF_10103-02 - Authentisieren einer Organisation am TI-M Dienst vorausgesetzt. Die Komponente Messenger-Service für die Organisation wird im Verlauf des Anwendungsfalles erstellt. Abbildung 9: Laufzeitsicht - Bereitstellung eines Messenger-Service für eine Organisation

### AF_10064-02

- Titel: Föderationszugehörigkeit eines Messenger-Service prüfen
- Verbindlichkeit: MUSS
- Kapitel: 5.1.3 Föderationszugehörigkeit prüfen
- Stand: 2024-12-09

Dieser Anwendungsfall prüft, ob ein Messenger-Service zugehörig zur TI-Messenger-Föderation ist, und gilt für alle Anwendungsfälle, welche die Matrix-Domain eines Messenger-Services überprüfen müssen. Für die Prüfung der Zugehörigkeit der Matrix-Domain zur TI-Messenger-Föderation verwendet der Messenger-Proxy eine Föderationsliste, die vom Registrierungs-Dienst seines TI-M FD bereitgestellt wird. Die Speicherdauer der Föderationsliste des Messenger-Proxies ist limitiert. Die Aktualisierung der Föderationsliste erfolgt wie in 5.1.7 Aktualisierung der Föderationsliste beschrieben.

Tabelle 6: Föderationszugehörigkeit eines Messenger-Service prüfen

| AF_10064 | Föderationszugehörigkeit eines Messenger-Service prüfen

| Akteur | -

| Auslöser | Der Messenger-Proxy empfängt oder sendet ein Matrix-Event und MUSS die im Request enthaltenen MXIDs auf Domain-Zugehörigkeit zur TI-Messenger-Föderation prüfen.

| Komponenten | Messenger-Proxy Matrix-Homeserver

| Vorbedingungen | keine

| Eingangsdaten | Matrix-Event

| Ergebnis | Der Messenger-Proxy leitet das Matrix-Event an den Homeserver weiter oder sendet ein HTTP 403 an den Sender. (siehe A_25534 - Fehlschlag Föderationsprüfung)

| Ausgangsdaten | Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Das auslösende Matrix-Event am Messenger-Proxy wird in der folgenden Abbildung nicht gezeigt. Abbildung 10: Laufzeitsicht - Föderationszugehörigkeit eines Messenger-Service prüfen

### A_26017

- Titel: AF_10064 - Matrix-Domain Teil der Föderationsliste & Aktualitätscheck
- Verbindlichkeit: MUSS
- Kapitel: 5.1.3 Föderationszugehörigkeit prüfen
- Stand: 2024-11-15

Es MUSS sichergestellt werden, dass der Registrierungs-Dienst die Föderationsliste auf Aktualität überprüft, bevor eine aktualisierte Liste durch den Messenger-Proxy abgerufen werden kann. Ebenfalls MUSS sichergestellt werden, dass der Messenger-Proxy tatsächlich überprüft, ob die Matrix-Domain des anderen Messenger-Service Teil der Föderationsliste ist.

### A_26018

- Titel: AF_10064 - Aktualität - Föderationsliste Messenger-Proxy
- Verbindlichkeit: MUSS
- Kapitel: 5.1.3 Föderationszugehörigkeit prüfen
- Stand: 2024-11-15

Es MUSS sichergestellt werden, dass die Föderationsliste vom Messenger-Proxy aktuell ist. Dafür MUSS der Messenger-Proxy in einem festen Intervall von einmal pro Stunde eine aktuelle Liste beim Registrierungs-Dienst anfordern.

### AF_10063-01

- Titel: Austausch von Events zwischen Akteuren innerhalb einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 5.1.4 Austausch von Events zwischen Akteuren innerhalb einer Organisation
- Stand: 2025-11-07

Dieser Anwendungsfall ermöglicht es Akteuren, welche sich in einem gemeinsamen Raum innerhalb eines Messenger-Service befinden, Nachrichten auszutauschen und weitere durch die Matrix-Spezifikation festgelegte Aktionen (Events) auszuführen.

Tabelle 7: Austausch von Events zwischen Akteuren innerhalb einer Organisation

| AF_10063 | Austausch von Events zwischen Akteuren innerhalb einer Organisation

| Akteur | Akteure in der Rolle "User"

| Auslöser | Alle Matrix-Events die innerhalb eines Messenger-Service einer Organisation ausgeführt werden

| Komponenten | TI-Messenger Client A + B Messenger-Proxy Matrix-Homeserver Push-Gateway

| Vorbedingungen | Die Akteure sind am selben Messenger-Service angemeldet. Jeder Akteur hat einen zugelassenen TI-M Client. Die Teilnehmer sind einem gemeinsamen Raum beigetreten.

| Eingangsdaten | Matrix-Event

| Ergebnis | Das Matrix-Event wurde am TI-Messenger Client B erfolgreich verarbeitet. Optional erfolgt eine Benachrichtigung an Akteur B über das Event in dem Chatraum. (Sofern Akteur B Benachrichtigungen für diesen Event-Typ aktiviert hat.)

| Ausgangsdaten | Abhängig vom Matrix-Event

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Hierbei handelt es sich um eine vereinfachte Laufzeitansicht, in der zum Beispiel die TLS-Terminierung am Messenger-Proxy auf Grund der Übersichtlichkeit nicht berücksichtigt wurde. Die in der Abbildung rot dargestellten Linien symbolisieren den Kommunikationsverlauf des auslösenden Matrix-Request. Für die vereinfachte Darstellung wird vorausgesetzt, dass die TI-M Clients der beteiligten Akteure online sind. Abbildung 11: Laufzeitsicht - Austausch von Events zwischen Akteuren innerhalb einer Organisation

### AF_10061-04

- Titel: Einladung von Akteuren außerhalb einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 5.1.5 Einladung von Akteuren außerhalb einer Organisation
- Stand: 2025-11-07

In diesem Anwendungsfall wird ein Akteur außerhalb einer Organisation eingeladen. Für die Suche nach Akteuren außerhalb der Organisation kann das VZD-FHIR-Directory verwendet werden. Ist die MXID des gesuchten Akteurs dort nicht vorhanden, muss es die Möglichkeit geben, die Kontaktaufnahme auch auf anderen Wegen zu ermöglichen, mindestens mittels manueller Eingabe der MXID. Weitere Optionen wie z. B. QR-Code-Scans sind zulässig.

Tabelle 8: AF - Einladung von Akteuren außerhalb einer Organisation

| AF_10061 | Einladung von Akteuren außerhalb einer Organisation

| Akteur | Akteur in der Rolle "User"

| Auslöser | Akteur A möchte mit Akteur B außerhalb einer Organisation einen gemeinsamen Chatraum einrichten.

| Komponenten | TI-Messenger Client A + B Messenger-Proxy A + B Matrix-Homeserver A + B VZD-FHIR-Directory Push-Gateway B

| Vorbedingungen | Die Akteure sind an ihren Messenger-Services angemeldet. Die verwendeten Messenger-Services sind Bestandteile der TI-Messenger-Föderation. Einladender ist Mitglied des Chatraums, in den eingeladen wird. Einladender verfügt in diesem Chatraum über einen hinreichenden Powerlevel, um einen Teilnehmer einzuladen zu können.

| Eingangsdaten | Invite-Event

| Ergebnis | Akteur A und Akteur B sind beide im Chatraum zu dem die Einladung ausgesprochen wurde. Optional erfolgt eine Benachrichtigung an Akteur B über die Einladung in den Chatraum. (Hat Akteur B den Akteur A auf seine BlockedUser-Liste gesetzt, dann erfolgt keine Benachrichtigung.)

| Ausgangsdaten | Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Hierbei handelt es um eine vereinfachte Laufzeitansicht, in der z. B. die TLS-Terminierung am Messenger-Proxy auf Grund der Übersichtlichkeit nicht berücksichtigt wurde. Details zur optionalen Suche im VZD-FHIR-Directory sind im Anwendungsfall AF_10036 in [gemSpec_VZD_FHIR_Directory] beschrieben. Ebenfalls wurde für eine vereinfachte Darstellung darauf verzichtet, die Berechtigungsprüfung nach 5.2 Berechtigungsmanagement aufzuschlüsseln. In dieser Laufzeitansicht lädt der Akteur A den Akteur B unmittelbar in einen gemeinsamen Chatraum ein.

Abbildung 12: Laufzeitsicht - Einladung von Akteuren außerhalb einer Organisation

### AF_10062-03

- Titel: Austausch von Events zwischen Akteuren außerhalb einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 5.1.6 Austausch von Events zwischen Akteuren außerhalb einer Organisation
- Stand: 2025-11-07

In diesem Anwendungsfall können Akteure, welche sich in einem gemeinsamen Raum befinden, Nachrichten austauschen und weitere in der Matrix-Spezifikation festgelegte Aktionen ausführen. Dieser Anwendungsfall setzt die erfolgreiche Annahme eines Invite-Events durch einen oder mehrere beteiligte Akteure voraus. Die Prüfung auf Domainzugehörigkeit findet bei jedem Event der Server-Server Kommunikation statt. In diesem Anwendungsfall sind die beteiligten Akteure in einem gemeinsamen Chatraum und auf unterschiedlichen Messenger-Services verteilt.

Tabelle 9: AF - Austausch von Events zwischen Akteuren außerhalb einer Organisation

| AF_10062 | Austausch von Events zwischen Akteuren außerhalb einer Organisation

| Akteur | Akteur in der Rolle "User"

| Auslöser | Alle Matrix-Events die zwischen Messenger-Services unterschiedlicher Organisationen ausgeführt werden.

| Komponenten | TI-M Client A + B Messenger-Proxy A + B Matrix-Homeserver A + B Push-Gateway B

| Vorbedingungen | Die Akteure sind an ihren Messenger-Services angemeldet. Beide Akteure sind Teilnehmer eines gemeinsamen Raumes. Die Messenger-Proxies verfügen über eine aktuelle Föderationsliste.

| Eingangsdaten | Matrix-Event

| Ergebnis | Das Matrix-Event wurde am TI-Messenger Client B erfolgreich verarbeitet. Optional erfolgt eine Benachrichtigung an Akteur B über das Event in dem Chatraum. (Sofern Akteur B Benachrichtigungen für diesen Event-Typ aktiviert hat.)

| Ausgangsdaten | Abhängig vom Matrix-Event, Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Hierbei handelt es um eine vereinfachte Laufzeitansicht, in der z. B. die TLS-Terminierung am Messenger-Proxy auf Grund der Übersichtlichkeit nicht berücksichtigt wurde. Es wird in dem Anwendungsfall von lediglich zwei beteiligten Akteuren ausgegangen. Auf die bei der Berechtigungsprüfung nach 5.2 Berechtigungsmanagement durch den Messenger-Proxy notwendigen Interaktionen wird in der Laufzeitsicht verzichtet. Die in der Abbildung rot dargestellten Linien symbolisieren den Kommunikationsverlauf des auslösenden Matrix-Request.

Abbildung 13: Laufzeitsicht - Austausch von Events zwischen Akteuren außerhalb einer Organisation

### AF_10378

- Titel: Aktualisierung der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-12-09

Der Anwendungsfall beschreibt, wie ein TI-M FD ressourcenschonend die Föderationsliste vom VZD-FHIR-Directory aktualisiert und eine aktuelle Kopie der Liste am Registrierungs-Dienst und Messenger-Proxy vorhält.

Tabelle 10: AF - Aktualisierung der Föderationsliste

| Attribute | Bemerkung

| Akteur | System

| Auslöser | Scheduler Schnittstelleaufruf

| Komponenten | Messenger-Proxy Registrierungs-Dienst FHIR-Proxy Auth-Service

| Vorbedingungen | keine

| Eingangsdaten | optional: aktuell verwendete Versionsnummer der Föderationsliste (FLVersion_MP) (Wenn die Version übergeben wird, dann wird nur bei einer veralteten Version eine neue Föderationsliste vom VZD-FHIR-Directory bereitgestellt.)

| Ergebnis | Der Messenger-Proxy erhält die Information, eine aktuelle Liste zu besitzen, oder eine neue Föderationsliste, sofern eine aktuellere Version vorliegt.

| Ausgangsdaten | status Föderationsliste x5c-Zertifikatsliste (enthält mindestens das Signaturzertifikat als erstes Element)

Die folgende Abbildung beschreibt, wie der Messenger-Proxy seine lokal vorgehaltene Föderationsliste aktualisiert. Für die Aktualisierung der Föderationsliste muss der Messenger-Proxy diese beim Registrierungs-Dienst seines TI-M FD anfragen. Hierbei übergibt der Messenger-Proxy die durch ihn gespeicherte Versionsnummer der Föderationsliste im Request an den Registrierungs-Dienst. Die Prüfung auf Aktualität erfolgt durch den Abgleich der Versionen der Föderationslisten. Bei Übereinstimmung der Versionsnummer wird für den Messenger-Proxy keine neue Föderationsliste durch den Registrierungs-Dienst bereitgestellt. Ist die Versionsnummer größer als die vom Messenger-Proxy übergebene, dann wird durch den Registrierungs-Dienst eine aktualisierte Föderationsliste zur Verfügung gestellt. Bei jeder Anfrage eines Messenger-Proxys beim Registrierungs-Dienst nach einer aktuellen Föderationsliste muss der Registrierungs-Dienst die Aktualität der durch ihn ausgelieferten Liste sicherstellen, indem er die von ihm gespeicherte Version der Föderationsliste im Bedarfsfall mit einer aktuelleren Version, die vom FHIR-Proxy bezogen wurde, überschreibt. Ein Download der Föderationsliste ist nur notwendig, wenn eine neuere Version auf dem FHIR-Proxy existiert. Die Struktur der Föderationsliste ist in [gemSpec_VZD_FHIR_Directory] beschrieben. Nach dem Abruf der Föderationsliste vom Registrierungs-Dienst, durch den Messenger-Proxy, muss dieser die Signatur der Föderationsliste prüfen. Abbildung 14: Laufzeitansicht - Aktualisierung der Föderationsliste

Das in der Abbildung "Laufzeitansicht - Aktualisierung der Föderationsliste" referenzierte Sequenzdiagramm "Provider authentifizieren und Föderationsliste abrufen": Abbildung 15: Provider authentifizieren und Föderationsliste abrufen

Das in der Abbildung "Laufzeitansicht - Aktualisierung der Föderationsliste" referenzierte Sequenzdiagramm "Signatur der Föderationsliste prüfen":

Abbildung 16: Signatur der Föderationsliste prüfen

### A_25637-01

- Titel: Aktualisierung der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS die Föderationsliste stündlich abfragen. Die Prüfung auf Aktualität der Föderationsliste des Registrierungs-Dienstes MUSS zusätzlich bei jeder Anfrage durch einen Messenger-Proxy zur Bereitstellung der Föderationsliste über eine Abfrage beim FHIR-Proxy des VZD-FHIR-Directory erfolgen, sofern die durch den Registrierungs-Dienst vorgehaltene Föderationsliste älter als eine Stunde ist.

### A_26413

- Titel: Attribute des Registrierungsdienstes für Aktualisierungsfunktionalität der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registierungs-Dienst MUSS folgende Attribute und ihre Typen definieren und vorhalten:

Tabelle 11: Spezifische Attribute für das Handling der Föderationsliste am Registrierungs-Dienst

| Attribut | Typ | Beschreibung | Wertebereich

| HealthState_VZD | Zustand | Typ hält Gesundheitszustand von Komponenten des VZD-FHIR-Directorys auf Basis ihres Antwortverhaltens vor. | gesund, ungesund

| HealthStateCheck_VZD | hochzählender Iterator | Typ hält die Menge der Wiederholungsversuche der Prüfung des Gesundheitszustandes des VZD-FHIR-Directory vor. | 0<=HealthStateCheck_VZD<=3

| Alter_Föderationsliste | hochzählender Zeitzähler | Typ hält das aktuelle Alter der Föderationsliste ab dem Zeitpunkt der letzten Aktualisierung vor. | min: 0s

| TTL_Föderationsliste | Lebensdauer | Typ beschreibt den oberen Grenzwert, den eine Föderationsliste alt sein darf. | Konstanter Wert: 72h

### A_26415

- Titel: Abfrage der Föderationsliste am VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS die aktuelle TI-M Föderationsliste anhand eines gültigen provider-accesstoken am VZD-FHIR-Directory abrufen und an der internen Schnittstelle I_internVerification bereitstellen. Für den Abruf MUSS die am FHIR-Proxy des VZD-FHIR-Directory bereitgestellte Operation getFederationList (GET /tim-provider-services/FederationList/federationList.jws) aufgerufen werden.

### A_25638

- Titel: Caching der Föderationsliste nach Abfrage beim VZD-FHIR-Directory
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS die Föderationsliste für Abfragen der Messenger-Proxies cachen, um nicht bei jeder Anfrage eines Proxies eine Anfrage an das VZD-FHIR-Directory zu stellen.

### A_26417

- Titel: Prüfung des HealthState und Änderung der Vorhaltezeit der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS seine eigene Vorhaltezeit der Föderationsliste auf einen festgelegten Wert von 72 Stunden (TTL_Föderationsliste) verlängern, sofern das VZD-FHIR-Directory nicht innerhalb einer definierten Antwortzeit erreichbar und weitere Aktualisierungsversuche erfolglos bleiben (HealthState_VZD und HealthStateCheck_VZD).

### A_25636

- Titel: Maximale Alter der Föderationsliste
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-07-31

Der Messenger-Proxy MUSS die Kommunikation zu anderen Matrix-Homeservern einstellen, wenn Alter_Föderationsliste den Wert von TTL_Föderationsliste erreicht.

### A_26418

- Titel: Prüfung des HealthState der Föderationsliste und Auslösen eines Incidents
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS ein Incident-Event erzeugen, welches durch ein Drittsystem aufgefangen werden kann (z. B. ein ITSM-System) und es MUSS ein Incident beim VZD-FHIR-Directory-Anbieter eingestellt werden, sofern das VZD-FHIR-Directory nicht innerhalb einer definierten Antwortzeit erreichbar und weitere Aktualisierungsversuche erfolglos bleiben (HealthState_VZD und HealthStateCheck_VZD).

### A_26419

- Titel: Weiternutzung einer vorgehaltenen Föderationsliste im Falle eines Incidents
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS die vorgehaltene Föderationsliste weiterhin bereitstellen, bis zur Behebung eines Aktualisierungsstörfalls bzw. -incidents, aber höchstens bis zum Erreichen der festgelegten Vorhaltezeit (TTL_Föderationsliste).

### A_26421

- Titel: Prüfung der Signatur der Föderationsliste durch Messenger-Proxy
- Verbindlichkeit: MUSS
- Kapitel: 5.1.7 Aktualisierung der Föderationsliste
- Stand: 2024-09-26

Der Messenger-Proxy MUSS sicherstellen, dass seine lokale Kopie der Föderationsliste nur dann aktualisiert wird, wenn die Signatur der Föderationsliste anhand des Signaturzertifikats gültig ist.

### A_25537-01

- Titel: Aktualisierung der Föderationsliste bei fehlgeschlagener Föderationsprüfung
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Prüfung der Föderationszugehörigkeit
- Stand: 2025-11-26

Kann ein zu prüfender Servername nicht in der Föderationsliste gefunden werden, so MUSS der TI-M Fachdienst zunächst bei seinem Registrierungs-Dienst eine neue Version abrufen.

### A_25534-01

- Titel: Fehlschlag der Föderationsprüfung nach Aktualisierung
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Prüfung der Föderationszugehörigkeit
- Stand: 2025-11-26

Kann nach Aktualisierung der Föderationsliste ein Servername weiterhin nicht in der Liste gefunden werden, so MUSS der TI-M Fachdienst die Anfrage mit HTTP 403 und dem Fehlercode M_FORBIDDEN ablehnen.

### A_25368-01

- Titel: Maximal eine Einladung in /createRoom
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.1 Client-Server Prüfungen
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS beim Anlegen eines Raumes mittels /createRoom sicherstellen, dass der Parameter invite mit maximal einer MXID befüllt ist und die Anfrage andernfalls mit HTTP 400 und dem Fehlercode M_FORBIDDEN ablehen.

### A_25532-01

- Titel: Föderationsprüfung von Einladungen
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.1 Client-Server Prüfungen
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS bei Einladung per /invite oder /createRoom die eingeladene MXID auf Föderationszugehörigkeit prüfen.

### A_26328-01

- Titel: Föderationsprüfung eingehender Medienanfragen
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.1 Client-Server Prüfungen
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS bei eingehender Kommunikation auf folgenden Endpunkten die Pfadkomponente {serverName} auf Föderationszugehörigkeit prüfen:

- GET /_matrix/media/v3/download/{serverName}/{mediaId}

- GET /_matrix/media/v3/download/{serverName}/{mediaId}/{fileName}

- GET /_matrix/media/v3/thumbnail/{serverName}/{mediaId}

### A_25540-02

- Titel: Föderationsprüfung eingehender authentisierter Kommunikation
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.2 Server-Server Prüfungen
- Stand: 2025-11-26

Ist auf einem eingehenden Request im Authorization-Header das Attribut origin¹ gesetzt, so MUSS der TI-M Fachdienst den enthaltenen Servernamen auf Föderationszugehörigkeit prüfen. ¹ [Server-Server API/#request-authentication]

### A_25541-02

- Titel: Föderationsprüfung ausgehender authentisierter Kommunikation
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.2 Server-Server Prüfungen
- Stand: 2025-11-26

Ist auf einem ausgehenden Request im Authorization-Header das Attribut destination¹ gesetzt, so MUSS der TI-M Fachdienst den enthaltenen Servernamen auf Föderationszugehörigkeit prüfen. ¹ [Server-Server API/#request-authentication]

### A_26329-01

- Titel: Föderationsprüfung ausgehender .well-known Anfragen
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.2 Server-Server Prüfungen
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS bei ausgehender Kommunikation zum Endpunkt /.well-known/matrix/server den im Host-Header enthaltenen Servernamen auf Föderationszugehörigkeit prüfen.

### A_26341-01

- Titel: Föderationsprüfung ausgehender Medienanfragen
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1.2 Server-Server Prüfungen
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS bei ausgehender Kommunikation auf folgenden Endpunkten die Pfadkomponente {serverName} auf Föderationszugehörigkeit prüfen:

- GET /_matrix/media/v3/download/{serverName}/{mediaId}

- GET /_matrix/media/v3/download/{serverName}/{mediaId}/{fileName}

- GET /_matrix/media/v3/thumbnail/{serverName}/{mediaId}

### A_25045-02

- Titel: Funktionsumfang der Berechtigungskonfiguration im User Interface
- Verbindlichkeit: MUSS
- Kapitel: 5.2.2.1 Berechtigungen setzen
- Stand: 2025-11-26

Der TI-M Client MUSS in seinem UI für die Konfiguration der Berechtigungen folgende Varianten unterstützen:

- Basiseinstellung ist "allow all" und der Akteur pflegt eine Block-List.

- Basiseinstellung ist "block all" und der Akteur pflegt eine Allow-List.

Auf der Block- bzw. Allow-List MÜSSEN mindestens einzelne User eingetragen werden können.

### A_26016

- Titel: Basiseinstellung vorgeben
- Verbindlichkeit: MUSS
- Kapitel: 5.2.2.1 Berechtigungen setzen
- Stand: 2025-11-10

Der TI-M Client MUSS ermöglichen, dass ein TI-Messenger-Anbieter die Basiseinstellung der Berechtigungskonfiguration vordefinieren kann.

### A_25043

- Titel: Berechtigungskonfiguration in Accountdaten speichern
- Verbindlichkeit: MUSS
- Kapitel: 5.2.2.1 Berechtigungen setzen
- Stand: 2025-11-07

Der TI-M Client MUSS die Berechtigungskonfiguration aus den Accountdaten des Matrix-Homeservers [Client-Server API/#client-config] beziehen und Änderungen an der Berechtigungskonfiguration in den Accountdaten des Matrix-Homeservers speichern.

### A_26021-01

- Titel: Durchsetzung der akteurspezifischen Berechtigungskonfiguration
- Verbindlichkeit: MUSS
- Kapitel: 5.2.3 Berechtigungsprüfung
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS eingehende Einladungen gegen die vom Akteur hinterlegte Berechtigungskonfiguration prüfen und nicht erlaubte Einladungen mit HTTP 403 und dem Fehlercode M_FORBIDDEN ablehnen.

### A_22965-01

- Titel: Push-Benachrichtigungen Messenger-Anbieter
- Verbindlichkeit: MUSS
- Kapitel: 5.4.3 TI-M Client App
- Stand: 2025-10-10

TI-Messenger-Anbieter MÜSSEN sicherstellen, dass Push-Benachrichtigungen erst nach expliziter Zustimmung der Nutzer erfolgen (Opt-In) dürfen.

### A_25033

- Titel: Bereitstellung Push Gateway
- Verbindlichkeit: MUSS
- Kapitel: 5.4.4 Push-Gateway
- Stand: 2024-06-10

Für TI-M Clients für mobile Szenarien MUSS ein Push-Gateway bereitgestellt werden, über welches die App mit Push-Benachrichtigungen beliefert wird.

### A_25286

- Titel: Push-Gateway API
- Verbindlichkeit: MUSS
- Kapitel: 5.4.4 Push-Gateway
- Stand: 2024-06-10

Das Push-Gateway MUSS für Homeserver eine API gemäß [Push Gateway API] bereitstellen.

### A_25034

- Titel: TI-M Fachdienst - Push Notifications Datenschutz
- Verbindlichkeit: MUSS
- Kapitel: 5.4.5 TI-M FD
- Stand: 2024-06-10

Der TI-M Fachdienst MUSS das Push-Format "event_id_only" beim Anlegen eines Pushers über die [Client-Server API/#push-notifications] durchsetzen.

### A_22808-01

- Titel: Push-Benachrichtigungen Timing
- Verbindlichkeit: MUSS
- Kapitel: 5.4.5 TI-M FD
- Stand: 2024-02-21

Push-Nachrichten MÜSSEN vor dem Versenden um einen Zufallswert von 0-10 Sekunden verzögert werden, um timingbasierte Profilbildung zu erschweren.

### A_26200

- Titel: Unterstützte Raumversionen am Client
- Verbindlichkeit: MUSS
- Kapitel: 5.5 Raumversionen
- Stand: 2025-11-07

Der TI-M Client MUSS die Raumversionen 9, 10 und 11 gemäß [Room Versions] unterstützen.

### A_26201

- Titel: Unterstützte Raumversionen am Fachdienst
- Verbindlichkeit: MUSS
- Kapitel: 5.5 Raumversionen
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS die Raumversionen 9, 10 und 11 gemäß [Room Versions] unterstützen.

### A_26202

- Titel: Erlaubte Raumversionen beim Erstellen von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 5.5 Raumversionen
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS die Verwendung anderer Raumversionen als 9 und 10 beim Erstellen von Räumen verhindern, z. B. indem er entsprechende Requests an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.

### A_26248

- Titel: Default-Raumversion beim Erstellen von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 5.5 Raumversionen
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS beim Erstellen von Räumen standardmäßig Raumversion 10 verwenden, sofern vom TI-M Client keine andere Version angefragt wurde.

### A_26203

- Titel: Erlaubte Raumversionen beim Upgrade von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 5.5 Raumversionen
- Stand: 2024-09-26

Der TI-M Fachdienst MUSS Upgrades auf andere Raumversionen als 9 und 10 verhindern, z. B. indem er entsprechende Requests an den Endpunkt /rooms/{roomId}/upgrade mit einer HTTP 400 Response ablehnt.

### A_26338-02

- Titel: Erzeugung und Verwendung der Custom State Events für Raumnamen und -thema
- Verbindlichkeit: MUSS
- Kapitel: 5.6.1.1 TI-M Client
- Stand: 2025-11-26

Verwendet der TI-M Client in einem Raum des Typs de.gematik.tim.roomtype.default.V1 die Standard State Events m.room.name oder m.room.topic, so MUSS er auch die Custom State Events de.gematik.tim.room.name bzw. de.gematik.tim.room.topic mit identischem Schema und Inhalt verwenden.

### A_25820-01

- Titel: Auswertung der Custom State Events für Raumnamen und -thema
- Verbindlichkeit: SOLL
- Kapitel: 5.6.1.2 Matrix-Homeserver
- Stand: 2024-09-26

An allen Stellen, an denen gemäß [Matrix Specification] die Standard State Events m.room.name und m.room.topic ausgewertet werden, SOLL der Matrix-Homeserver stattdessen die Inhalte der Custom State Events de.gematik.tim.room.name und de.gematik.tim.room.topic verwenden. Dies betrifft insbesondere die Zusammenstellung des Stripped State¹ von Räumen, die Replikation von State Events im Rahmen von Raum-Upgrades und die serverseitige Suche in Events. ¹ [Client-Server API/#stripped-state]

### A_25426

- Titel: Verwendung des Chatroom-Typen für föderierte und intersektorale Kommunikation
- Verbindlichkeit: MUSS
- Kapitel: 5.6.2.1 TI-M Client
- Stand: 2025-11-07

Der TI-M Client MUSS den Custom Room Type de.gematik.tim.roomtype.default.v1 für die föderierte und intersektorale Kommunikation mit Hilfe eines parametrisierten Aufrufs des /createRoom Endpunktes erzeugen und verwenden.

### A_25814-01

- Titel: Verwendung des Raumtypen für föderierte und intersektorale Kommunikation als Standard
- Verbindlichkeit: MUSS
- Kapitel: 5.6.2.1 TI-M Client
- Stand: 2025-11-07

Der TI-M Client MUSS standardmäßig den Raumtyp de.gematik.tim.roomtype.default.v1 verwenden, sofern nicht explizit ein anderer, von der gematik zugelassener Custom Room Type durch den raumerzeugenden Nutzer ausgewählt wird.

### A_28595

- Titel: gematik Raumtyp V2
- Verbindlichkeit: MUSS
- Kapitel: 5.6.2.1 TI-M Client
- Stand: 2025-11-26

Der TI-M Client MUSS den Raumtyp de.gematik.tim.roomtype.default.v2 unterstützen. In diesem sind die Standard Matrix Events für Name und Topic zu verwenden und nicht die gematik spezifischen Events de.gematik.tim.room.topic und de.gematik.tim.room.name.

### A_28596

- Titel: geamtik Raumtyp V2
- Verbindlichkeit: MUSS
- Kapitel: 5.6.2.2 Matrix-Homeserver
- Stand: 2025-11-26

Der TI-M Fachdienst MUSS die Verwendung vom Raumtyp de.gematik.tim.roomtype.default.v2 verhindern, z. B. indem er entsprechende Requests an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.

### A_25818-01

- Titel: Entgegennehmen von Room Types für föderierte und intersektorale Kommunikation
- Verbindlichkeit: MUSS
- Kapitel: 5.6.2.2 Matrix-Homeserver
- Stand: 2025-03-12

Der Matrix-Homeserver MUSS den Custom Room Type de.gematik.tim.roomtype.default.v1 entgegennehmen können, ohne diesen auszuwerten, abzuweisen oder mit einer Fehlermeldung zu reagieren.

### A_28337

- Titel: Automatische serverseitige Löschung von Medien
- Verbindlichkeit: MUSS
- Kapitel: 5.7.1.2 Medien
- Stand: 2025-11-26

TI-M Fachdienste DÜRFEN Medien NICHT ohne vorige Bestätigung des Akteurs, der den Upload durchgeführt hat Löschen.

### A_28597

- Titel: Quota für Löscherinnerung (Medien)
- Verbindlichkeit: KANN
- Kapitel: 5.7.1.2 Medien
- Stand: 2025-11-26

TI-M Fachdienste KÖNNEN den Akteur nur um die Löscherlaubnis ersuchen, wenn der Speicherplatz für die hochgeladenen Medien des Akteurs einen konfigurierbaren Wert (mindestens 1GB) überschreitet.

### A_28598

- Titel: Intervall für Löscherinnerungen (Medien)
- Verbindlichkeit: KANN
- Kapitel: 5.7.1.2 Medien
- Stand: 2025-11-26

TI-M Fachdienste KÖNNEN den Akteur nur nach einem konfigurierbaren Zeitintervall (mindestens 6 Monate) erneut um eine Löschung der Medien ersuchen.

### A_28564

- Titel: Löschen von verwaisten Räumen
- Verbindlichkeit: SOLL
- Kapitel: 5.7.1.3 Räume
- Stand: 2025-11-26

TI-M Fachdienste SOLLEN Räume löschen, wenn diese nur State Events enthalten und es nur Membership-Events im Zustand invite gibt, die älter als 14 Tage sind.

### A_28342

- Titel: Verlassen und Vergessen von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 5.7.2 Clientseitiges Löschen
- Stand: 2025-11-26

TI-M Clients MÜSSEN Nutzern erlauben Räume über die Nutzung der APIs /leave und /forget vom Client zu löschen. Dabei können Clients diese Operationen wahlweise getrennt oder nur kombiniert auslösbar machen.

### A_28343

- Titel: Anzeige historischer Räume
- Verbindlichkeit: MUSS
- Kapitel: 5.7.2 Clientseitiges Löschen
- Stand: 2025-11-26

TI-M Clients MÜSSEN Räume, die verlassen aber noch nicht mittels /forget vergessen wurden, per /sync abfragen und in ihrem UI zugänglich machen.

### A_28344

- Titel: Keine serverseitige Kombination von /leave und /forget
- Verbindlichkeit: DARF NICHT
- Kapitel: 5.7.2 Clientseitiges Löschen
- Stand: 2025-11-26

TI-M Fachdienste DÜRFEN bei Aufruf der API /leave NICHT automatisch ein /forget ausführen.

### A_28345

- Titel: Serverseitiges Löschen nach /forget
- Verbindlichkeit: MUSS
- Kapitel: 5.7.2 Clientseitiges Löschen
- Stand: 2025-11-26

TI-M Fachdienste MÜSSEN einen Raum und dessen Inhalte lokal löschen, wenn:

- der Raum privat ist (im Sinne von Join Rules und History Visibility) und

- keiner der Nutzer des Homservers im Raum die Membership invite oder join hat und

- alle Nutzer des Homeservers, deren Membership im Raum leave oder ban ist, den Raum per /forget von ihren Clients entfernt haben.

Diese Löschung MUSS innerhalb von 7 Tagen ab letztem /forget erfolgen.

### A_25575-01

- Titel: Nachrichtenbasiertes Löschen per Redaction
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

TI-M Clients MÜSSEN ihren Nutzern erlauben eigene Nachrichten per Redaction innerhalb von 24h ab origin_server_ts zu löschen.

### A_28358

- Titel: Serverseitige Zeitgrenze für Redactions
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

TI-M Fachdienste MÜSSEN Redactions der eigenen Nachrichten eines Nutzers ablehnen wenn seit origin_server_ts des zu redactenden Events mehr als 24h vergangen sind.

### A_28354

- Titel: Warnhinweis beim Auslösen von Redactions
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

TI-M Clients MÜSSEN ihre Nutzer vor jedem Auslösen einer Redaction per Warnhinweis darauf hinweisen, dass die Nachricht irreversibel und für alle Gesprächsteilnehmer gelöscht wird.

### A_25576-01

- Titel: Lokale Anwendung von Redactions
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

TI-M Clients MÜSSEN m.room.redaction Events analog zu Matrix-Homeservern anwenden und betroffene Event-Inhalte aus ihrem lokalen Speicher löschen.

### A_25577-01

- Titel: Kennzeichnung von Nachrichten nach Redactions
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

TI-M Clients MÜSSEN von Redactions betroffene Nachrichten kennzeichnen und den löschenden Akteur sowie Datum und Uhrzeit der Löschung ersichtlich machen.

### A_28355

- Titel: Kaskadierung von Redactions bei Event Replacements
- Verbindlichkeit: MUSS
- Kapitel: 5.7.3 Redactions
- Stand: 2025-11-26

Ist eine zu löschende Nachricht Ausgangspunkt von Event Replacements, so MÜSSEN TI-M Clients neben dem Event selbst auch alle Replacements redacten.
