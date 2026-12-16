# gemSpec_TI-M_ePA V1.2.0

> **Wortlaut der gematik, wird wörtlich zitiert.** Code und Tests zitieren die Sätze
> dieser Datei über Duvet. Nichts umformulieren, glätten oder übersetzen: die Datei
> wird von `scripts/requirements/convert.py` aus der veröffentlichten Spezifikation
> erzeugt, siehe [README](../../scripts/requirements/README.md).

Quelle: <https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_ePA/gemSpec_TI-M_ePA_V1.2.0/>

### A_25488

- Titel: IDP-Sek_KTR
- Verbindlichkeit: MUSS
- Kapitel: 2.2.1 Authentifizierungs-Dienst für Akteure in der Rolle "Versicherter"
- Stand: 2025-10-13

Als Authentifizierungs-Dienst für die Akteure in der Rolle "Versicherter" MUSS der sektorale IDP mit Anbieterzulassung nach [gemAnbT_IDP-Sek_KTR_ATV] verwendet werden, der die Akteure für die Fachdienste ePA, eRezept und TI-M beheimatet.

### A_26382

- Titel: Auftrennung separater Benutzeroberflächen in Module
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client ePA
- Stand: 2024-11-13

Die TI-M Clients ePA MÜSSEN die Benutzeroberflächen und damit verbundenen Funktionalitäten derart modularisieren, dass der Client für Akteure in der Rolle "Versicherter" und der Org-Admin-Client unabhängig voneinander ausgeliefert und betrieben werden können.

### A_26383-01

- Titel: Keine Administrationsfunktion für Akteure in der Rolle "Versicherter"
- Verbindlichkeit: MUSS
- Kapitel: 3.1 TI-M Client ePA
- Stand: 2025-11-26

Anbieter von TI-M Clients ePA MÜSSEN sicherstellen, dass an Akteure in der Rolle "Versicherter" kein TI-M Client ePA mit Administrationfunktionalität für andere als das eigene Nutzerkonto ausgeliefert wird.

### A_27055

- Titel: Maximales Inaktivitätsintervall bis zur Sperre des TI-M Clients
- Verbindlichkeit: DARF NICHT
- Kapitel: 3.1 TI-M Client ePA
- Stand: 2024-12-04

Das maximale Inaktivitätsintervall bis zur automatischen Sperre des TI-M Clients DARF NICHT größer sein als die maximale Dauer gemäß A_26512-*.

### A_25681-01

- Titel: VZD-FHIR-Directory Suche
- Verbindlichkeit: MUSS
- Kapitel: 3.1.1 VZD-FHIR-Directory
- Stand: 2024-11-13

Der TI-M Client ePA MUSS für die Suche im VZD-FHIR-Directory die Schnittstelle /fdv/search verwenden.

### A_26015-01

- Titel: Unterbindung öffentlicher Räume (Client)
- Verbindlichkeit: MUSS
- Kapitel: 3.1.3 Weitere Ergänzungen/Einschränkungen zur Matrix-Spezifikation
- Stand: 2025-11-26

Der TI-M Client ePA DARF dem Akteur sowohl im Rahmen der Raumerzeugung als auch bei bestehenden Räumen NICHT erlauben eine oder mehrere der folgenden Einstellungen auszuwählen:

- Join Rule: public, knock, restricted oder knock_restricted

- History Visibility: world_readable

- Room Directory Visibility: public

### A_25696

- Titel: OIDC mit pushed authorization requests
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.1 Schnittstelle für Authentifizierungsverfahren
- Stand: 2024-06-10

Der TI-Messenger Service für ePA MUSS für die Registrierung eines neuen Accounts und für das Login eines Akteurs in der Rolle Versicherter den OIDC authorization code flow mit pushed authorization requests am sektoralen IDP unterstützen.

### A_25996-01

- Titel: Unterbindung öffentlicher Räume (Fachdienst)
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2025-11-26

Der TI-M Fachdienst ePA MUSS Anfragen an den Endpunkten /createRoom, /rooms/{roomId}/state/{eventType}/{stateKey} und /directory/list/room/{roomId} mit HTTP 400 und M_INVALID_ROOM_STATE ablehnen wenn im resultierenden Raum eine oder mehrere der folgenden Einstellungen zutreffen würden:

- Join Rule: public, knock, restricted oder knock_restricted

- History Visibility: world_readable

- Room Directory Visibility: public

### A_28587

- Titel: Unterbindung der Abfrage öffentlicher Räume (Fachdienst)
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2025-11-26

Der TI-M Fachdienst ePA MUSS GET und POST - Anfragen am Endpunkt /_matrix/client/v3/publicRooms zur Abfrage von öffenlichen Räumen mit HTTP 403 und M_FORBIDDEN ablehnen.

### A_26290

- Titel: Verbot von Profilabfragen ohne gemeinsame Räume
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2024-11-13

Der TI-M Fachdienst ePA MUSS Requests zu den folgenden Endpunkten mit einer HTTP 403 Response ablehnen, sofern der anfragende Nutzer keine gemeinsamen Räume mit dem angefragten Nutzer hat:

- GET /_matrix/client/v3/profile/{userId}

- GET /_matrix/client/v3/profile/{userId}/avatar_url

- GET /_matrix/client/v3/profile/{userId}/displayname

### A_26375

- Titel: Verbot von Suchabfragen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2024-11-13

Der TI-M Fachdienst ePA MUSS am Endpunkt /_matrix/client/v3/user_directory/search die Auslieferung von Nutzerprofilen unterbinden, indem er das Feld results in seiner Response immer leer belässt.

### A_26348-01

- Titel: Periodische Entfernung von Nutzern aus verwaisten Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2025-11-17

Der TI-M Fachdienst ePA MUSS in regelmäßigen Abständen lokale Nutzer aus Räumen entfernen, in denen sich nur Versicherte befinden. Als im Raum befindlich MUSS dabei jeder Nutzer angesehen werden, dessen Membership den Wert join oder invite aufweist. Beim Entfernen von Nutzern MUSS deren Membership auf den Wert leave gesetzt werden, ohne dass der Raum als vergessen¹ markiert wird. Die Entscheidung, ob ein Nutzer Versicherter ist oder nicht, MUSS durch Abgleich des Domainteils der MXID gegen die aktuell am Messenger-Proxy verfügbare Föderationsliste erfolgen. ¹ [Client-Server API/#post_matrixclientv3roomsroomidforget]

### A_26349

- Titel: Konfigurierbares Intervall für die periodische Entfernung von Nutzern aus verwaisten Räumen
- Verbindlichkeit: MUSS
- Kapitel: 3.2.2.3 Ergänzungen zur Matrix-Spezifikation
- Stand: 2024-11-13

Der TI-M Fachdienst MUSS das Intervall für die periodische Entfernung von lokalen Nutzern aus Räumen, in denen sich nur Versicherte befinden, konfigurierbar gestalten.

### A_25690

- Titel: AF_10060 - Messenger-Service für ePA - Bereitstellung nur für Kostenträger
- Verbindlichkeit: MUSS
- Kapitel: 5.1 Einschränkung zu Anwendungsfall AF_10060 - Bereitstellung eines Messenger-Service für eine Organisation
- Stand: 2024-08-26

Ein Messenger-Service für ePA MUSS nur von Kostenträgern im Gesundheitswesen (=professionOID 1.2.276.0.76.4.59) bereitgestellt werden können.

### A_26000

- Titel: AF_10060 - Messenger-Service für ePA - Föderationslisteneintrag
- Verbindlichkeit: MUSS
- Kapitel: 5.1 Einschränkung zu Anwendungsfall AF_10060 - Bereitstellung eines Messenger-Service für eine Organisation
- Stand: 2024-06-10

Bei der Bereitstellung eines Messenger-Service für ePA MUSS beim Eintragen der Domain in der Föderationsliste der Wert von "isInsurance" mit "true" belegt werden.

### AF_10234

- Titel: Identifikation und Login eines Benutzers
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Anwendungsfall
- Stand: 2024-12-09

Damit Versicherte die Messenger-Funktion der ePA-App ihrer Krankenkasse nutzen können, müssen sich diese am IDP ihrer Krankenkasse identifizieren und erhalten damit Zugang zu deren TI-Messenger Service. Die Authentifizierung von Versicherten für die Registrierung von TI-Messenger Accounts und für das Login am Homeserver erfolgt am sektoralen IDP mittels OIDC.

Tabelle 2: AF - Identifikation und Login eines Benutzers

| Attribute | Bemerkung

| Akteur | Versicherter, welcher gleichzeitig auch das ePA-FdV benutzt.

| Auslöser | Der Akteur benutzt die Login- oder Registrierungs-Funktion seines TI-M Clients

| Komponenten | TI-M Client im ePA-FdV Messenger-Proxy Matrix-Homeserver (als Relying Party des sektoralen IDP) Sektoraler IDP

| Eingangsdaten | Login-Call am aufgerufenen Client des Akteurs

| Ergebnis | Der Akteur erhält einen nutzbaren Zugang zum TI-Messenger Service seiner Krankenkasse (bei Nutzung der Registrierungsfunktion). Akteur ist mit seinem Client am Matrix Homeserver eingeloggt und kann anschließend über diesen kommunizieren.

| Ausgangsdaten | Neuer Nutzeraccount auf dem Homeserver (bei Nutzung der Registrierungsfunktion) aktive User-Session im TI-M Client unter Benutzung eines gültigen access token

| Diagrammvariablen | {homeserver_client_api_url}: Hostname des Matrix-Homeserver, z.B. https://myprovider.homeserver-tim.de, zzgl. Basispfad zum gültigen Client-API /_matrix/client/v3 {sidp}: ID des sektoralen IDPs, die vom Homeserver beauskunftet wird {sektoraler_idp_url}: Der am Homeserver konfigurierte FQDN des sektoralen IDP als OIDC IDP {redirect_uri}: Die vollständige Callback-Adresse für den OIDC Flow {client_url}: URL der TI-M Clients

Die Laufzeitsicht zeigt sowohl die Registrierung eines Benutzer-Accounts als auch den Login eines Akteurs am Homeserver des TI-Messengers Service. Die in der Box "Verhaltensänderung, ..." dargestellte Änderung betrifft notwendige Anpassungen am Messenger-Proxy, um damit Redirects vom Homeserver aufzufangen, auszuwerten und anhand der Auswertung über einen entsprechende Endpoint am sektoralen IDP einen PAR (ein Pushed Authorization Request) nach dessen Vorgaben zu erstellen. Abbildung 5 : Laufzeitsicht - Identifikation und Login eines Benutzers

### A_25706-01

- Titel: AF_10234 - Erzeugung der MXID bei Registrierung
- Verbindlichkeit: MUSS
- Kapitel: 5.2.1 Anwendungsfall
- Stand: 2025-11-26

Der TI-M FD ePA MUSS im Rahmen der Registrierung von Akteuren in der Rolle Versicherter den Localpart der MXID mit der KVNR im Lowercase-Format belegen. Für den Domainteil MUSS die Matrix Domain der Krankenkasse für Versicherte in Form eines DNS Namens verwendet werden.

### A_25707

- Titel: AF_10234 - Erzeugung des Display Name
- Verbindlichkeit: SOLL
- Kapitel: 5.2.1 Anwendungsfall
- Stand: 2024-06-10

Der TI-M FD ePA SOLL im Fall der Registrierung oder des Logins den Display Name für die Accounts der Akteure in der Rolle Versicherter aus dem id_token vom sektoralen IDP übernehmen (claim urn:telematik:claims:display_name). Ist dies nicht möglich, so SOLL der TI-M FD ePA den Display Name sinnvoll aus anderen Bestandteilen des id_token zusammensetzen.

### AF_10233

- Titel: AF_10233 Versicherteneinladung unterbinden
- Verbindlichkeit: MUSS
- Kapitel: 5.3.1.2 Server-Server Prüfungen
- Stand: 2024-12-09

Dieser Anwendungsfall erweitert die in der TI-M Basis definierte Prüflogik für den Messenger-Proxy, neben der Föderationsprüfung ist zusätzlich zu prüfen, dass der Einladende und der Eingeladene nicht der Gruppe Versicherte zuzuordnen sind. Für die Prüfung der Zugehörigkeit verwendet der Messenger-Proxy die Information isInsurance aus der Föderationsliste.

Tabelle 3: AF - Versicherteneinladung unterbinden

| Attribute | Bemerkung

| Auslöser | Anfrage am Messenger Proxy

| Komponenten | Messenger-Proxy

| Vorbedingung | Szenario 1: Beide Kommunikationspartner haben einen Benutzeraccount mit einer Domain, welche in der Föderationsliste als "isInsurance" gekennzeichnet wurde (Kennzeichen für eine Versichertendomain). Szenario 2: Mind. einer der Kommunikationspartner hat einen Benutzeraccount mit einer Domain, welche in der Föderationsliste NICHT als "isInsurance" gekennzeichnet wurde.

| Eingangsdaten | Matrix Invite Event

| Ergebnis | Szenario 1: Ablehnung der Einladung, wenn der Sender und der Empfänger beides Akteure in der Rolle Versicherter sind. Szenario 2: Weiterleitung der Einladung, wenn der Sender oder der Empfänger kein Akteur in der Rolle Versicherter ist.

Abbildung 7: Versicherteneinladung unterbinden

### A_25705

- Titel: AF_10233 - Versicherteneinladung unterbinden
- Verbindlichkeit: MUSS
- Kapitel: 5.3.1.2 Server-Server Prüfungen
- Stand: 2024-06-10

Der Messenger-Proxy des TI-M FD ePA MUSS im Rahmen der Client-Server Prüfungen Anfragen auf Invite-Events prüfen. Sind der Sender und der Empfänger beide Akteure in der Rolle Versicherter dann MUSS die Einladung vom TI-Messenger-Proxy abgelehnt werden. Ein Akteur ist als Versicherter zu identifizieren, wenn die Domain seiner MXID über den Wert "true" im Feld "isInsurance" innerhalb der Föderationsliste verfügt.

### A_25704

- Titel: AF_10233 - Versicherteneinladung erlauben
- Verbindlichkeit: MUSS
- Kapitel: 5.3.1.2 Server-Server Prüfungen
- Stand: 2024-06-10

Der Messenger-Proxy des TI-M FD ePA MUSS im Rahmen der Server-Server Prüfungen Anfragen auf Invite-Events prüfen. Ist der Sender oder der Empfänger KEIN Akteur in der Rolle Versicherter, dann MUSS die Einladung vom TI-Messenger-Proxy weitergeleitet werden. Ein Akteur ist als Versicherter zu identifizieren, wenn die Domain seiner MXID über den Wert "true" im Feld "isInsurance" innerhalb der Föderationsliste verfügt.

### A_25044-01

- Titel: Event Type für Berechtigungskonfiguration
- Verbindlichkeit: MUSS
- Kapitel: 5.3.2 Weitere Anpassungen
- Stand: 2024-11-13

Der TI-M Client ePA MUSS für die Ablage der Berechtigungskonfiguration in den Accountdaten des Matrix-Homeservers de.gematik.tim.account.permissionconfig.epa.v1 als Event Type verwenden.

### A_25258-01

- Titel: Schema der Berechtigungskonfiguration
- Verbindlichkeit: MUSS
- Kapitel: 5.3.2 Weitere Anpassungen
- Stand: 2024-11-13

Die Daten der Berechtigungskonfiguration MÜSSEN dem JSON-Schema [api-messenger/src/schema/TI-M_ePA/permissionConfig_V1.json] entsprechen.

### A_28338

- Titel: Serverseitige Löschung von Events nur nach Nutzerbestätigung
- Verbindlichkeit: DARF NICHT
- Kapitel: 5.4.1.1 Matrix-Events
- Stand: 2025-11-26

TI-M ePA Fachdienste DÜRFEN Matrix-Events NICHT ohne vorige Bestätigung aller lokalen Teilnehmer des Raumes löschen. Redactions sind von dieser Regelung ausgenommen.

### A_28593

- Titel: Quota für Löscherinnerungen (Events)
- Verbindlichkeit: KANN
- Kapitel: 5.4.1.1 Matrix-Events
- Stand: 2025-11-26

TI-M ePA Fachdienste KÖNNEN den Akteur nur um die Löscherlaubnis ersuchen, wenn die gesendeten und empfangenen Events des Akteurs einen konfigurierbaren Wert (mindestens 1GB) überschreiten.

### A_28594

- Titel: Intervall für Löscherinnerungen (Events)
- Verbindlichkeit: KANN
- Kapitel: 5.4.1.1 Matrix-Events
- Stand: 2025-11-26

TI-M ePA Fachdienste KÖNNEN den Akteur nur nach einem konfigurierbaren Zeitintervall (mindestens 6 Monate) erneut um eine Löschung ersuchen.
