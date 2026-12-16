# gemSpec_TI-M_Pro V1.1.1

> **Wortlaut der gematik, wird wörtlich zitiert.** Code und Tests zitieren die Sätze
> dieser Datei über Duvet. Nichts umformulieren, glätten oder übersetzen: die Datei
> wird von `scripts/requirements/convert.py` aus der veröffentlichten Spezifikation
> erzeugt, siehe [README](../../scripts/requirements/README.md).

Quelle: <https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Pro/gemSpec_TI-M_Pro_V1.1.1/>

### A_27147

- Titel: Erweiterte Administration von Benutzeraccounts
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1.1 TI-M Client Pro für Akteure in der Rolle "Org-Admin" (Org-Admin-Client)
- Stand: 2024-12-06

Der Org-Admin-Client MUSS folgende Verwaltungsaktionen, bezogen auf die Nutzer von Messenger-Services, die durch die eigene Organisation verwaltet werden, unterstützen:

- Direktes oder indirektes (provisioniertes) Anlegen eines Nutzers

- Zurücksetzen der Login Credentials

### A_25507

- Titel: Abmeldung statt Sperre bei Web-Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client als Web-Anwendung
- Stand: 2024-09-26

Ein browserbasierter TI-M Client Pro MUSS anstelle einer App-Sperre über eine Funktion zur automatischen Abmeldung verfügen, die nach einer bestimmten Zeit der Inaktivität ausgelöst wird.

### A_25508

- Titel: Dauer der Inaktivität für automatische Abmeldung
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client als Web-Anwendung
- Stand: 2024-09-26

Die Dauer der Inaktivität, nach der ein browserbasierter TI-M Client Pro automatisch abmeldet, MUSS durch den Akteur konfigurierbar und standardmäßig auf eine Stunde eingestellt sein.

### A_26282

- Titel: Automatische Abmeldung bei geschlossenem Client
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client als Web-Anwendung
- Stand: 2024-09-26

Die automatische Abmeldung des browserbasierten TI-M Client Pro MUSS auch dann wirksam sein, wenn der Client zum Zeitpunkt der Auslösung nicht geöffnet ist.

### A_25536

- Titel: Abschottung von Inhalten in Web-Clients
- Verbindlichkeit: MUSS
- Kapitel: 3.1.2.1 TI-M Client als Web-Anwendung
- Stand: 2024-09-26

Web-Clients MÜSSEN sicherstellen, dass sensible Daten im Browser (z. B. OLM-Keys, ACCESS_TOKEN) nicht durch andere Anwendungen, die ebenfalls im Browser ausgeführt werden, ausgelesen werden können.

### A_25325-01

- Titel: Erzeugung öffentlicher Räume
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.1 Ergänzungen zum Erstellen von / Verhalten in Räumen
- Stand: 2025-11-26

Der TI-M Client Pro MUSS dem Akteur erlauben Räume anzulegen, in denen die Join Rule auf public gesetzt ist. In diesem Fall MUSS m.federate = false im creation_content gesetzt werden.

### A_25324-01

- Titel: Deaktivierung der Verschlüsselung beim Anlegen von Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.1 Ergänzungen zum Erstellen von / Verhalten in Räumen
- Stand: 2025-11-26

Der TI-M Client Pro MUSS sicherstellen, dass unverschlüsselte Räume nur angelegt werden können wenn mindestens eine der folgenden Einstellungen gewählt wurde:

- Join Rule: public, restricted oder knock_restricted

- History Visibility: world_readable

### A_25562-01

- Titel: Hinweis auf Öffentlichkeit eines Raums
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3.1 Ergänzungen zum Erstellen von / Verhalten in Räumen
- Stand: 2025-11-26

Der TI-M Client Pro MUSS Räume durch geeignete UI-Elemente kennzeichnen wenn mindestens eine der folgenden Einstellungen gewählt wurde:

- Join Rule: public

- History Visibility: world_readable

- Verschlüsselung: inaktiv

### A_26347

- Titel: Hinweis vor Einladung weiterer Chatteilnehmer
- Verbindlichkeit: SOLL
- Kapitel: 3.1.3.1 Ergänzungen zum Erstellen von / Verhalten in Räumen
- Stand: 2024-09-26

Der TI-M Client Pro SOLL dem Nutzer vor Einladung weiterer Teilnehmer in einen Raum einen Hinweis anzeigen, der darauf hinweist, dass nur entsprechend legitimierte Nutzer (bspw. bei Versicherten deren Stellvertreter) eingeladen werden dürfen.

### A_26172-01

- Titel: Schnittstelle für die VZD-FHIR-Directory Suche
- Verbindlichkeit: MUSS
- Kapitel: 3.1.4 VZD-FHIR-Directory
- Stand: 2025-11-10

Der TI-M Client Pro MUSS für die Suche im VZD-FHIR-Directory die Schnittstelle /search verwenden.

### A_25566

- Titel: I_requestToken
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1 I_requestToken
- Stand: 2024-09-26

Der TI-M Fachdienst Pro MUSS die Schnittstelle I_requestToken für die Ausstellung eines ID_TOKENS (RegService-OpenID-Token) am Registrierungs-Dienst bereitstellen.

### A_25567

- Titel: Authentifizierte Akteure
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1 I_requestToken
- Stand: 2024-09-26

Der Registrierungs-Dienst MUSS sicherstellen, dass nur für authentifizierte Akteure in der Rolle "Org-Admin" ein RegService-OpenID-Token ausgestellt wird.

### A_25572

- Titel: Zertifikatsablauf
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1 I_requestToken
- Stand: 2025-10-13

Bevor das Signaturzertifikat für den RegService-OpenID-Token abläuft, MUSS vom TI-Messenger-Anbieter ein neues beantragt werden und das neue Signaturzertifikat an das VZD-FHIR-Directory übermittelt werden.

### A_25564-01

- Titel: Aufbau des RegService-OpenID-Token
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 RegService-OpenID-Token
- Stand: 2025-11-26

Das RegService-OpenID-Token ist ein JSON-Web-Token und MUSS folgende Attribute enthalten:

| HEADER { "alg": "BP256R1", "typ": "JWT" "x5c": [ "<X.509 Sig-Cert, base64-encoded DER>" ] } PAYLOAD { "iss": "<URL des Registrierungs-Dienst-Endpunkts, über den das Token ausgestellt wurde>", "aud": "<URL des owner-authenticate-Endpunkts am VZD-FHIR-Directory>", "professionOID": "<ProfessionOID der Organisation>", "idNummer": "<TelematikID der Organisation>", "iat": "1516239022", "exp": "1516242622" }

### A_25571

- Titel: Signatur RegService-OpenID-Token
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 RegService-OpenID-Token
- Stand: 2024-09-26

Für die Signatur des RegService-OpenID-Token MUSS der private Schlüssel des Signaturzertifikats C.FD.SIG verwendet werden.

### A_25568

- Titel: Gültigkeitsdauer RegService-OpenID-Token
- Verbindlichkeit: MUSS
- Kapitel: 3.2.1.1.1 RegService-OpenID-Token
- Stand: 2024-09-26

Die Gültigkeitsdauer des RegService-OpenID-Tokens DARF NICHT mehr als eine Stunde betragen.

### A_26445-01

- Titel: TiMessengerInformation Schnittstelle
- Verbindlichkeit: SOLL
- Kapitel: 3.2.2 Messenger-Service
- Stand: 2025-11-17

Der Messenger-Proxy Pro SOLL eine Schnittstelle auf Basis von [api-messenger/src/openapi/TiMessengerInformation.yaml] implementieren.

### A_26515-01

- Titel: Zutrittsbeschränkung für öffentliche Räume
- Verbindlichkeit: MUSS
- Kapitel: 3.2.3.1 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-26

Der TI-M FD MUSS in Räumen mit der Join Rule public sicherstellen, dass diese immer mit m.federate=false erzeugt werden.

### A_28755

- Titel: Zutrittsbeschränkung für historische öffentliche Räume
- Verbindlichkeit: MUSS
- Kapitel: 3.2.3.1 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2026-02-09

Ist in einem Raum, die Join Rule public gesetzt, ohne dass gleichzeitig m.federate=false gesetzt ist, so MUSS der TI-M FD sicherstellen, dass nur solche Nutzer dem Raum beitreten können, die ihren Account auf demselben Homeserver haben auf dem der Raum erstellt wurde.

### A_28271

- Titel: Nachträgliches Erzeugen öffentlicher Räume
- Verbindlichkeit: MUSS
- Kapitel: 3.2.3.1 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-26

Der TI-M FD MUSS Anfragen am Endpunkt /rooms/{roomId}/state/{eventType}/{stateKey} mit HTTP 400 und M_INVALID_ROOM_STATE ablehnen wenn die Anfrage die Join Rule im Raum auf public setzt.

### A_26518

- Titel: Öffentliche Räume Client-API Auth
- Verbindlichkeit: MUSS
- Kapitel: 3.2.3.1 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

Der TI-M FD MUSS Requests zu den Endpunkten

- /_matrix/client/v3/directory/list/room/{roomId}¹

- /_matrix/client/v3/publicRooms2

nur authentifizierten Akteuren erlauben. ¹ [Client-Server API/#get_matrixclientv3directorylistroomroomid] 2 [Client-Server API/#get_matrixclientv3publicrooms]

### A_26520

- Titel: Öffentliche Räume Server-API
- Verbindlichkeit: MUSS
- Kapitel: 3.2.3.1 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2024-09-26

Der TI-M FD MUSS Requests zum Endpunkt /_matrix/federation/v1/publicRooms mit einer HTTP 403 Response ablehnen.

### A_25544

- Titel: Nutzung des TI-Messenger-Clients durch Drittsysteme
- Verbindlichkeit: KANN
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Um eine nahtlose Integration in z.B. Primär- (PVS, ZPVS, KIS, AVS etc.) oder Archivsysteme zu ermöglichen, KANN der TI-M Client Pro eine Schnittstelle zum Zugriff auf Daten durch Drittsysteme anbieten.

### A_25545

- Titel: Information über Nutzung des TI-Messenger-Clients durch Drittsysteme
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Bietet der TI-M Client Pro eine Schnittstelle zur Nutzung durch Drittsysteme, z.B. Primär- (PVS, ZPVS, KIS, AVS etc.) oder Archivsysteme an, MUSS er sicherstellen, dass Akteure bei Verwendung einer solchen Funktion geeignet darüber informiert werden, dass sie Daten aus dem geschützten Bereich des Clients hinausbewegen. Geeignet bedeutet dabei, dass darüber zumindest einmalig informiert wird, welche Daten in welches Drittsystem weitergeleitet werden.

### A_25509

- Titel: Verhinderung von Bildschirmaufnahmen
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Der TI-M Client Pro für mobile Szenarien MUSS die Anfertigung von Bildschirmaufnahmen standardmäßig verhindern.

### A_25510

- Titel: Warnung vor mangelndem Schutz von Bildschirmaufnahmen
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Wurde die Verhinderung von Bildschirmaufnahmen durch den Akteur deaktiviert, so MUSS der TI-M Client Pro für mobile Szenarien den Akteur bei Anfertigung von Bildschirmaufnahmen darüber informieren, dass diese nicht durch den Client geschützt sind und sich daraus Risiken ergeben können.

### A_25506

- Titel: Nachnutzung der Sperre übergeordneter Systeme
- Verbindlichkeit: KANN
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Der TI-M-Client Pro KANN eine vorhandene Sperre des übergeordneten Systems nachnutzen, um auf eine eigene App-Sperre zu verzichten. Im Fall von eigenständigen Clients kann dies eine Sperre des Betriebssystems sein, bei integrierten Clients die von KIS, PVS, AVS und ähnlichen.

### A_25505

- Titel: Prüfung auf konforme Sperre des übergeordneten Systems
- Verbindlichkeit: MUSS
- Kapitel: 4.1 Datenschutz und Sicherheit
- Stand: 2024-09-26

Wird der TI-M Client, der kein Web-Client ist, ohne aktive App-Sperre verwendet, MUSS er regelmäßig und wenigstens beim Öffnen prüfen, ob eine konforme Sperre im übergeordneten System (z.B. Betriebssystem, KIS, PVS, AVS etc.) aktiviert ist und bei negativem Prüfergebnis eine dedizierte App-Sperre aktivieren.

### A_26397

- Titel: TI-Messenger Anbieter - Produktverantwortung (Pro)
- Verbindlichkeit: MUSS
- Kapitel: 4.2 Betrieb
- Stand: 2025-10-13

Jeder Anbieter eines TI-Messenger Fachdienstes Pro, MUSS für Organisationen, die einen Messenger-Service vom Anbieter erhalten, sowohl den TI-M Client für Akteure in der Rolle "User" als auch den TI-M Client für Akteure in der Rolle "Org-Admin" (Org-Admin-Client) anbieten.

### AF_10059-02

- Titel: Organisationsressourcen im Verzeichnisdienst hinzufügen
- Verbindlichkeit: MUSS
- Kapitel: 5.1.1 Organisationsressourcen im Verzeichnisdienst hinzufügen
- Stand: 2024-12-09

Mit diesem Anwendungsfall macht ein Akteur in der Rolle "Org-Admin" Akteure seiner Organisation im TI-M Dienst für andere Akteure auffindbar und erreichbar. Dafür werden Endpoint-Ressourcen mit ihrer jeweiligen MXID im Organisationsverzeichnis (HealthcareService) des VZD-FHIR-Directory hinterlegt. Organisationen können mehrere FHIR-Ressourcen administrieren und somit eingehende Kommunikationsprozesse organisatorisch und thematisch strukturieren (siehe [gemSpec_VZD_FHIR_Directory]).

Tabelle 4: AF - Organisationsressourcen im Verzeichnisdienst hinzufügen

| AF_10059 | Organisationsressourcen im Verzeichnisdienst hinzufügen

| Akteur | Beauftragter Mitarbeiter einer Organisation in der Rolle "Org-Admin"

| Auslöser | Der Akteur in der Rolle "Org-Admin" möchte seine Organisation erreichbar machen, indem die MXIDs der Akteure der Organisation im VZD-FHIR-Directory hinterlegt werden.

| Komponenten | Org-Admin-Client TI-Messenger Registrierungs-Dienst Auth-Service FHIR-Proxy FHIR-Directory

| Vorbedingungen | Für die Organisation wurde ein Messenger-Service bereitgestellt und es existiert ein Eintrag der Organisation im FHIR-Directory. Der Administrator der Organisation verfügt über einen Org-Admin-Client Es existiert eine Vertrauensbeziehung zwischen dem Registrierungs-Dienst und dem VZD-FHIR-Directory (Übergabe des Zertifikates). Der Administrator der Organisation wurde vom Registrierungs-Dienst authentifiziert.

| Eingangsdaten | Org-Admin-Credentials, FHIR-Organisations-Ressourcen

| Ergebnis | FHIR-Organisations-Ressourcen aktualisiert, Status

| Ausgangsdaten | Aktualisierte VZD-FHIR-Directory-Datensätze

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Hierbei handelt es sich um eine vereinfachte Laufzeitansicht, in der zum Beispiel die TLS-Terminierung am FHIR-Proxy auf Grund der Übersichtlichkeit nicht berücksichtigt wurde.

Abbildung 2: Laufzeitsicht - Organisationsressourcen im Verzeichnisdienst hinzufügen

### AF_10058-02

- Titel: Akteur (User-HBA) im Verzeichnisdienst hinzufügen
- Verbindlichkeit: MUSS
- Kapitel: 5.1.2 Akteur (User-HBA) im Verzeichnisdienst hinzufügen
- Stand: 2024-12-09

Mit diesem Anwendungsfall wird ein Akteur in der Rolle "User-HBA" für Akteure anderer Messenger-Services auffindbar und erreichbar gemacht. Dafür werden FHIR-Ressourcen mit ihrer jeweiligen MXID des Akteurs im Personenverzeichnis (PractitionerRole) des VZD-FHIR-Directory hinterlegt. Um diesen Anwendungsfall ausführen zu können ist der Besitz eines HBA notwendig.

Tabelle 5: AF - Akteur (User-HBA) im Verzeichnisdienst hinzufügen

| AF_10058 | Akteur (User-HBA) im Verzeichnisdienst hinzufügen

| Akteur | Akteur in der Rolle "User-HBA"

| Auslöser | Ein Akteur in der Rolle "User-HBA" möchte sich im Personenverzeichnis erreichbar machen, indem er seine MXID in seinen Practitioner-Datensatz im VZD-FHIR-Directory hinterlegt.

| Komponenten | TI-Messenger-Client Authenticator zentraler IDP-Dienst FHIR-Proxy Auth-Service FHIR-Directory

| Vorbedingungen | Der Akteur ist bei einem gültigen Messenger-Service angemeldet. Der Akteur verfügt über einen zugelassenen TI-Messenger-Client. Das VZD-FHIR-Directory ist beim zentralen IDP-Dienst registriert. Der Akteur kann sich mit dem HBA am zentralen IDP-Dienst authentisieren.

| Eingangsdaten | HBA, FHIR-Practitioner-Ressourcen

| Ergebnis | FHIR-Practitioner-Ressourcen aktualisiert, Status

| Ausgangsdaten | aktualisierter Practitioner-Datensatz

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Hierbei handelt es sich um eine vereinfachte Laufzeitansicht in der zum Beispiel die TLS-Terminierung am FHIR-Proxy auf Grund der Übersichtlichkeit nicht berücksichtigt wurde. Darüber hinaus kann bei Nutzung NFC-fähiger HBAs und Endgeräte die Signatur der IDP Challenge auch ohne Konnektor direkt im Endgerät implementiert werden.

Abbildung 3: Laufzeitsicht - Akteur (User-HBA) im Verzeichnisdienst hinzufügen

### AF_10057-04

- Titel: Anmeldung eines Akteurs am Messenger-Service
- Verbindlichkeit: MUSS
- Kapitel: 5.1.3 Anmeldung eines Akteurs am Messenger-Service
- Stand: 2024-12-09

Mit diesem Anwendungsfall meldet sich ein Akteur an einen in der TI-Föderation zuständigen Messenger-Service an und registriert seinen TI-M Client als Endgerät. Der TI-M Client kann die Auswahl der Matrix-Domain des gewünschten Messenger-Service automatisieren oder durch andere Hilfsmittel wie z. B. QR-Codes unterstützten. Erfolgt dies nicht, so muss der TI-M Client dem Akteur die freie Eingabe der Matrix-Domain ermöglichen.

Tabelle 6: AF - Anmeldung eines Akteurs am Messenger-Service

| AF_10057 | Anmeldung eines Akteurs am Messenger-Service

| Akteur | Akteur in der Rolle "User"

| Auslöser | Ein Akteur möchte sich mit seinem TI-M Client bei einem Messenger-Service anmelden.

| Komponenten | TI-M Client Messenger-Proxy Matrix-Homeserver

| Vorbedingungen | Der Akteur verfügt über einen vom Anbieter unterstützen TI-M Client. Der Akteur kennt die URL des Messenger-Services oder die URL ist bereits in seinem TI-M Client konfiguriert. Der Akteur kann sich durch ein beim Matrix-Homeserver unterstütztes Authentisierungsverfahren identifizieren. Wird durch die Organisation ein eigenes Authentifizierungsverfahren verwendet, MUSS eine Anbindung an den Matrix-Homeserver erfolgt sein. Hinweis: Bei dem zweiten Faktor muss es sich nicht um für die Nutzer individuelle Faktoren handeln. Dieses schließt die gemeinsame Nutzung der SMC-B oder des HSM-B der LEI oder des KTR durch Angehörige dieser Institution als zweiten Faktor mit ein. Der verwendete Matrix-Homeserver ist in die Föderation integriert (valider Messenger-Service).

| Eingangsdaten | URL des Matrix-Homeservers

| Ergebnis | Ein Akteur hat sich erfolgreich an einem gültigen Messenger-Service angemeldet und mit einem zugelassenen Authentifizierungsverfahren erfolgreich authentisiert.

| Ausgangsdaten | Matrix-ACCESS_TOKEN, Matrix-REFRESH_TOKEN, MXID, device_id, Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. In dieser wird der Prozess einer Anmeldung eines Akteurs an einem Messenger-Service dargestellt. Sollte ein Akteur noch nicht an einem Matrix-Homeserver registriert sein, dann wird zunächst eine Registrierung des Akteurs mit der Operation POST /_matrix/client/register durchgeführt. Der Ablauf der Registrierung ist analog dem des Login-Verfahrens. Abbildung 4: Laufzeitsicht - Anmeldung eines Akteurs am Messenger-Service

### AF_10104-03

- Titel: Einladung von Akteuren innerhalb einer Organisation
- Verbindlichkeit: MUSS
- Kapitel: 5.1.4 Einladung von Akteuren innerhalb einer Organisation
- Stand: 2025-11-07

In diesem Anwendungsfall wird ein Akteur, der zu einer gemeinsamen Organisation gehört, in einen Raum eingeladen, um Aktionen auszuführen. Für die Suche nach Akteuren innerhalb einer gemeinsamen Organisation durchsucht ein TI-M Client das Nutzerverzeichnis seiner Organisation auf dem Matrix-Homeserver. Anschließend wird die Einladung vom Einladenden an den Messenger-Proxy übermittelt. Dieser prüft, ob die beteiligten Akteure bei ihm registriert sind. Ist dies der Fall, erfolgt die Weiterleitung an den Matrix-Homeserver der Akteure. Ist dies nicht der Fall, handelt es sich bei dem einzuladenden Akteur nicht um einen Akteur innerhalb der Organisation und die Einladung wird für die externe Zustellung weitergeleitet.

Tabelle 7: Einladung von Akteuren innerhalb einer Organisation

| AF_10104 | Einladung von Akteuren innerhalb einer Organisation

| Akteur | Akteur in der Rolle "User"

| Auslöser | Akteur A möchte Akteur B seiner Organisation in einen gemeinsamen Raum einladen.

| Komponenten | TI-Messenger Client A + B Messenger-Proxy Matrix-Homeserver Push-Gateway

| Vorbedingungen | Die Akteure sind am selben Messenger-Service angemeldet. Jeder Akteur hat einen zugelassenen TI-M Client. Einladender ist Mitglied des Chatraums, in den eingeladen wird. Einladender verfügt in diesem Chatraum über einen hinreichenden Powerlevel, um einen Teilnehmer einladen zu können.

| Eingangsdaten | Invite-Event

| Ergebnis | Akteur A und Akteur B sind beide im Chatraum, zu dem die Einladung ausgesprochen wurde. Optional erfolgt eine Benachrichtigung an Akteur B über die Einladung in den Chatraum. (Hat Akteur B den Akteur A auf seine BlockedUser-Liste gesetzt, dann erfolgt keine Benachrichtigung.)

| Ausgangsdaten | Status

In der Laufzeitsicht sind die Interaktionen zwischen den Komponenten, die durch den Anwendungsfall genutzt werden, dargestellt. Der für die zukünftige Kommunikation genutzte Chatraum wurde durch den einladenden Akteur bereits erstellt. Daher wird in diesem Anwendungsbeispiel ein /_matrix/client/v3/rooms/{roomId}/invite Event am Messenger-Proxy geprüft. Die folgende Darstellung zeigt lediglich die Einladung zwischen zwei Akteuren. Weitere Akteure können unabhängig von dieser Laufzeitsicht eingeladen werden (Hinweis: Group-Messaging). Abbildung 5: Einladung von Akteuren innerhalb einer Organisation

### A_26523

- Titel: Funktionsaccount als Endpunkt
- Verbindlichkeit: MUSS
- Kapitel: 5.2 Funktionsaccounts
- Stand: 2024-09-26

Der Org-Admin-Client MUSS einen Funktionsaccount als Endpoint-Ressource mit dem "payloadTyp: TI-Messenger chat" eines HealthcareService einer Organisation angelegen.

### A_26524

- Titel: Funktionsaccount Address
- Verbindlichkeit: MUSS
- Kapitel: 5.2 Funktionsaccounts
- Stand: 2024-09-26

Der Org-Admin-Client MUSS das address Attribut der Endpoint-Ressource mit der MXID des Funktionsaccounts im URI Format befüllen.

### A_26525

- Titel: Funktionsaccount Name
- Verbindlichkeit: MUSS
- Kapitel: 5.2 Funktionsaccounts
- Stand: 2024-09-26

Der Org-Admin-Client MUSS das name Attribut der Endpoint-Ressouce mit dem Displaynamen des Funktionsaccounts befüllen.

### A_25546

- Titel: ConnectionType persönlicher Funktionsaccount
- Verbindlichkeit: MUSS
- Kapitel: 5.2 Funktionsaccounts
- Stand: 2024-09-26

Der Org-Admin-Client MUSS für einen Funktionsaccount, der von einer oder mehreren natürlichen Personen betreut wird, an der Endpoint-Ressource den Code des EndpointDirectoryConnectionType auf "tim-fa" setzen.

### A_25547

- Titel: ConnectionType Funktionsaccount Chatbot
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Chatbot
- Stand: 2024-09-26

Der Org-Admin-Client MUSS für einen Funktionsaccount, der von einem automatisierten System abgebildet wird, an der Endpoint-Ressource den Code des EndpointDirectoryConnectionType auf "tim-bot" setzen.

### A_25553

- Titel: Displayname Chatbot
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Chatbot
- Stand: 2024-09-27

Wird ein Akteur durch einen Chatbot realisiert, MUSS folgende Bildungsregel für den Displaynamen auf dem Homeserver verwendet werden: <Name des Funktionsaccounts> (Chatbot).

### A_26389

- Titel: Event Type für Berechtigungskonfiguration
- Verbindlichkeit: MUSS
- Kapitel: 5.3.1 Akteursspezifische Berechtigungskonfiguration
- Stand: 2025-11-07

Der TI-M Client Pro MUSS für die Ablage der Berechtigungskonfiguration in den Accountdaten des Matrix-Homeservers de.gematik.tim.account.permissionconfig.pro.v1 als Event Type verwenden.

### A_26390

- Titel: Schema der Berechtigungskonfiguration
- Verbindlichkeit: MUSS
- Kapitel: 5.3.1 Akteursspezifische Berechtigungskonfiguration
- Stand: 2025-11-07

Die Daten der Berechtigungskonfiguration MÜSSEN dem JSON-Schema [api-messenger/src/schema/TI-M_Pro/permissionConfig_V1.json] entsprechen.

### A_28340

- Titel: Lokale Beschränkung der automatischen serverseitigen Löschung von Events
- Verbindlichkeit: MUSS
- Kapitel: 5.5.1.1 Matrix-Events
- Stand: 2025-11-26

Implementieren TI-M Pro Fachdienste Funktionen zum automatisch Löschen von Matrix-Events, so MUSS die Löschung serverlokal und ohne direkten Einfluss auf die Föderation erfolgen.

### A_28341

- Titel: Information über automatische serverseitige Löschung von Events
- Verbindlichkeit: MUSS
- Kapitel: 5.5.1.1 Matrix-Events
- Stand: 2025-11-26

Nutzen TI-M Pro Anbieter Funktionen zur automatischen serverseitigen Löschung von Matrix-Events, so MÜSSEN sie ihre Nutzer vorab darüber informieren.
