# LevelUp Content-Playbook (@levelupplay2026, YouTube @levelupplay2026)

## Ziel
Reichweite aufbauen mit GTA 6 (später weitere Spiele), dann eigene Spiele bewerben.

## Regeln
- Rockstar-Material (Screenshots/Logos in assets/rockstar) nur in eigenen, bearbeiteten Beiträgen. Keine Spoiler (Ende, Zwischensequenzen, Story-Wendungen), keine geleakten Inhalte.
- Keine fremden Songs ins Video schneiden. Musik: audio/levelup_vicecity_synthwave.mp3 (eigener, lizenzfreier Track) oder neue Tracks über vidIQ generate_music.
- Keine fremden YouTube/TikTok-Videos reposten. Keine gekauften Follower, Bots oder Spam.
- Jede Caption: Hook-Frage, Aufruf zum Kommentieren/Speichern/Folgen, Hinweis "Fan-Content, nicht mit Rockstar Games verbunden", 12-15 Hashtags.
- Format: Reels 9:16, 1080x1920, 12-20 s, Text in den ersten 0,5 s; Karussells 1080x1350 JPEG.

## Serien-Ideen (nach Klick-Recherche mit vidIQ)
1. GTA 6 Radio: alle Sender mit Songliste (tools/make_radio.py, Liste in assets/radio_tracklists_community.md)
2. Figuren-Steckbriefe (Jason, Lucia, Cal, Boobie, DreQuan, Real Dimez, Raul, Brian) aus assets/rockstar/shots
3. Die 6 Regionen einzeln
4. Tipps für den Start / Geld verdienen / Cheats (nur mit belegten Fakten)
5. PC-/Konsolen-Fakten

## OBERSTE REGEL (29.12., Nutzer): NICHTS OHNE SPRACHE
Jedes Video, das auf Instagram oder YouTube geht, braucht eine Sprecherstimme (Nicole). Musik allein zählt NICHT als Ton. Vor jedem Posten prüfen: Stimme vorhanden? Wenn nicht → nicht posten, HOLD.

## OBERSTE REGEL 2 (30.12., Nutzer zum Gauntlet-Reel: "Du berichtest über ein Auto, zeigst aber das Auto nicht. Das kann doch nicht sein.")
Das THEMA selbst muss im Bild sein, nicht nur der Ort, an dem es liegt. Geht es um ein Auto, eine Waffe, einen Gegenstand, muss genau dieses Ding groß zu sehen sein (am besten ab Sekunde 0). Ein GTADB-Foto vom Gebäude reicht dafür NICHT.
- Autos/Waffen/Gegenstände nur bauen, wenn es ein echtes Bild des Dings gibt: eigene PS5-Screenshots/Clips des Nutzers (bevorzugt) oder offizielle Rockstar-Bilder genau dieses Modells. Keine KI-Bilder als Ersatz (täuscht die Zuschauer).
- Mit GTADB-Fotos nur Themen, bei denen der Ort selbst das Thema ist (Easter Egg am Gebäude, Brunnen, Denkmal, Leuchtturm) – vorher prüfen: Sieht man auf dem Foto genau das, worüber die Stimme spricht?
- Aufbau (Nutzer 30.12.): SEKUNDE 0 = das Auto/der Gegenstand groß, "richtig schön schick" (bestes Bild, Nahaufnahme, Glanz/Licht, schneller Zoom), damit Interesse entsteht. ERST DANACH Stimme mit Erklärung, Ort-Foto und Karte.
- Bilder aus der Google-/Bildersuche (Nutzer 30.12.: "bei Google kriegst du 1000 Fotos"): erlaubt als Quelle für das Auto-Bild, nur echte Spiel-Screenshots ohne Wasserzeichen/YouTuber-Thumbnail, Quelle klein einblenden ("Image: <Seite>"). JEDES Bild vorher selbst ansehen – Titel/Dateiname lügen (30.12.: Radio-Times-Bild "gauntlet-garage" zeigte nur einen Mann vor der Garage, 12 Credits verloren).
- Technik-Problem 30.12.: Die Arbeitsumgebung darf Bild-Seiten (immediate.co.uk, gtabase.com, powerpyx.com, gtaboom.com …) nicht laden, also kann ich Bilder nicht ansehen, bevor ich baue. Nutzer muss diese Seiten in claude.ai → Einstellungen → Funktionen (Netzwerkzugriff) erlauben, oder eigene PS5-Screenshots liefern. Bis dahin keine Auto-/Waffen-Reels blind bauen.
- Zuschauer-Test um diesen Punkt erweitert: "Sieht man das, wovon die Stimme spricht?" Nein → HOLD.
- HOLD gesetzt (30.12.): 99zzzf Gold-AK, 99zzzg Martha-Pistole, 99zzzh Apfelfarm-Pickup. YouTube-Entwurf Gauntlet pausiert. Gauntlet ist auf Instagram schon online (media 18105248909449451).

## NEUE SERIE "FINDE DIE 10 FEHLER" (Nutzer 30.12.: "Mach Reels, wo du ein interessantes Foto nimmst und es mit 10 Fehlern duplizierst, sodass die Follower die 10 Fehler finden müssen" – "Alles GTA 6 Fotos")
- Werkzeug: tools/make_fehlersuche.py <key> (Konfig tools/fehlersuche.json; --preview <datei.jpg> zum Prüfen). Nur GTA-6-Fotos (GTADB /photos/6/, 3840x2160, viele Details). Stimme: tools/voice_timed.py (Zeilen mit Startzeit, Pause während Countdown).
- Aufbau: Hook "FIND 10 DIFFERENCES" + Stimme, 15 s Countdown mit Balken/Ticks, Auflösung Kreise 1-10, Frage "How many did you find?". Caption fordert Zahl in Kommentaren (Kommentare = Reichweite).
- Jede Änderung einzeln prüfen (Vergleichskacheln): keine sichtbaren Rechtecke/Schmierflecken; Mischung aus leicht (Farbe) und schwer (Gegenstand weg, gespiegelt).
- Teil 1 Streichelzoo (99zzzia, IG 31.12.), Teil 2 Pizzeria (99zzzib) gebaut 30.12.; Teil 3 Splatter-Haus (99zzzic), Teil 4 Apfelfarm (99zzzid) gebaut 31.12. (Countdown-Zahl-Fehler 16→15 behoben). Lehre 31.12.: clone-Entfernungen im Himmel hinterlassen graue Rechtecke → im Himmel lieber mirror/hue; mirror nie über Objektkanten (Fahne abgeschnitten) Vorrang beim Posten; nach 3 Teilen Zahlen vergleichen. Teil 5 Hog Stars (99zzzie, GTADB L5834) gebaut 31.12. 14:47 – Lehre: hue auf Flagge färbt den Mast mit (Mast kreuzt Box) → Boxen nie über Masten/Pfosten; hue im Himmel (Kran) bewirkt nichts; copy-Kreis sitzt an der Quelle, nicht am Ziel → für "Gegenstand verdoppeln" clone mit Box am Ziel + dx/dy verwenden. Zahlen 31.12. 14:47: Teil 1 nach 4 h 105 Reichweite, aber Skip 43 % (bester Wert bisher, sonst 51–75 %); v2-Reels 30.12. 157–169 (leicht besser als 102–128). Teil 6 Schrottplatz (99zzzif, GTADB L6080) gebaut 31.12. 18:47 – Lehre: mirror auf Fahrzeugen zeigt harte Rechtecke im Boden (Van, Abschleppwagen) → mirror nur bei gleichmäßigem Hintergrund; hue bei Bäumen/Palmen in der Box färbt Blätter lila → Box nie über Laub; fleckige Farbe bei matten Autos → sat_min 0,08–0,12 und Box eng ums Objekt; clone neben Schatten zieht dunkle Flecken rein → Quelle auf gleich heller Fläche. Zahlen 31.12. 18:47: Fehlersuche Teil 1 106 / Teil 2 100 Reichweite, 0 Saves – nicht besser als v2; beste neue Reels sind 'Ding groß ab Sek. 0' (Splatter Vitello 196, Gauntlet 192). Nach Zahlen von Teil 3 entscheiden: liegt auch Teil 3 <150, Fehlersuche auf 1×/Tag drosseln und mehr Auto-Fundort-Reels bauen. Weitere gute Fotos: L3628 Splattered House, L3815 Apfelfarm, L3767 Meli Melo Market, L5275 Gator Shack. Teil 7 Coastal Auto Care (99zzzig, GTADB L3492) gebaut 31.12. 21:50 – Lehre: hue mit sat_min ≤0,25 färbt Boden/teal Wand als Rechteck mit → bei Fahrzeugen auf Asphalt sat_min 0,35–0,4, bei Schildern 0,45–0,5; kleine Logos/Palmen-Bilder werden fleckig → nur große einfarbige Flächen; clone über Lampen/Schildern an Farbkanten schmiert → weglassen; nie 3 Änderungen auf engem Raum. ENTSCHEIDUNG 31.12. 21:50: Fehlersuche Teil 1/2 = 106/100 Reichweite, 0 Saves → max. 1×/Tag (10:47), andere Slots 'Ding groß ab Sek. 0'. Problem 31.12.: Von 16 GTADB-Fotos der legendary-cars zeigt KEINES das Auto (nur Gebäude) → neue Auto-Reels brauchen PS5-Clips/Screenshots vom Nutzer oder freigeschaltete Bildseiten. Pizza-Auto 99zzzj vor dem Posten neu gerendert: extra_photos zeigte 4 s lang nur Treppe statt Auto → extra_photos nur, wenn das Ding drauf ist. Noch gute Fehlersuche-Fotos: L2796 Janak's Garage, L3408 Ricardo's Auto & Tires, L2378. Teil 8 Leuchtturm (99zzzk, GTADB L3422) gebaut 01.01. – Lehre: Vögel im Himmel hinzufügen (clone von weiter weg) gibt sichtbare hellere/dunklere Quadrate (Verlauf/Vignette) → nur entfernen, mit kleinem Versatz (≤70 px) und Box, die den ganzen Vogel umfasst; weiße Fläche vor Himmel einfärben: tint mit only_gray + neuer Option not_blue (Himmel ausnehmen), val_min 0,32 gegen schwarze Nachbarflächen; Gegenstand am Bildrand → crop verschieben, sonst ragt der Lösungskreis aus dem Bild. Zahlen 01.01. 10:47: Fehlersuche Teil 1/2/3 = 106/101/102 Reichweite, 0 Saves → bleibt bei 1×/Tag; Pizza-Auto 111 (nach ~10 h), Splatter Vitello 219, Gauntlet 194 = bestes Format.

- 01.01. 14:47: Kein Post (Fehlersuche schon 1×/Tag um 10:47, kein 'Ding groß'-Reel bereit). Geprüft: 18 GTADB-Fotos aus map-data cats vehicle-spawns/motorcycles – keines zeigt das Fahrzeug groß (nur Gebäude; L2729 grüner Supersportwagen klein am Rand, L2730 SUV klein; L2465/L2943/L3080/L3257/L3274 sind winzige Video-Standbilder). map-data hat Feld 'pic' (/pics/<auto>.webp auf playwithmuteeb.com) = Bild des Autos, Host aber im Netz gesperrt. Zahlen 01.01. 14:47: Fehlersuche Teil 4 nach ~4 h 106 (Teil 1-4 alle 102–106, 0 Saves); Splatter Vitello 219, Gauntlet 195, Geisterkatze 170, Pizza-Auto 111; fast alles andere 103–111 → Konto kommt über ~110 nur mit 'Ding groß'. Ohne PS5-Clips/Bildquelle vom Nutzer kein Nachschub in diesem Format möglich.
- 01.01. 18:47: Kein Post (gleiche Lage: Fehlersuche 1×/Tag erledigt, kein 'Ding groß'-Reel). YouTube Teil 4 versucht → Limit 3/3, ab 02.01. 11:00 TR. Zahlen unverändert: Follower 10; Splatter Vitello 219, Gauntlet 195, Geisterkatze 170, Rest 102–112; Fehlersuche Teil 1 Skip 43 %/Ø 7,7 s = beste Haltezeit, aber keine Reichweite. Warteschlange: 4 Fehlersuche (5–8).
- 01.01. 21:47: Kein Post (21:47 laut Tagesplan nur Spiele-Reels, keine mehr da; Fehlersuche 1×/Tag erledigt). YouTube Pacific-Limit 3/3 unverändert bis 02.01. 11:00 TR. Zahlen: Follower 10; Fehlersuche Teil 4 107 (Skip 49 %); Splatter Vitello 219, Gauntlet 195, Geisterkatze 170, Rest 102–135. Warteschlange 4 postbar → kein Nachschub nötig.
- 02.01. 10:47: Fehlersuche Teil 5 Hog Stars gepostet (media 17902008873420810). YouTube Teil 4 + Teil 5 veröffentlicht (2/3 heute). Teil 9 Kirche Grayson (99zzzl, GTADB L3808) gebaut – Lehren: Vögel auf Dachfirst horizontal mit Himmel daneben ersetzen (vertikal = hellerer Kasten wegen Verlauf); Wandlampen/Schilder mit Quelle direkt darunter/darüber (seitlich lagen dunkle Säulen); Dachgauben auf schrägem Dach nicht entfernbar (Schmiere); tint only_gray auf hellgrauer Putzwand gibt Rechteck → weglassen; Zinnen/Turmkante gegen Himmel nicht entfernen; von 2 Mülltonnen nur eine umfärben (Laub daneben wird sonst blau). Zahlen 02.01.: unverändert, Fehlersuche 1–4 = 102–108, Splatter Vitello 219, Gauntlet 195, Geisterkatze 171; Rest 103–135. Warteschlange 4 postbar (Teile 6–9).
- 02.01. 14:47: Kein Post (Fehlersuche 1×/Tag um 10:47 erledigt, kein 'Ding groß'-Reel bereit). YouTube: keine neuen Entwürfe offen (alte Guide-Entwürfe vor 23.12. ohne Stimme bleiben liegen), heute 2/3. Zahlen (Windsor-Cache ~4 h): Fehlersuche 1–4 = 102–108, 0 Saves; Splatter Vitello 219, Gauntlet 195, Geisterkatze 171, Rest 104–135; Follower-Wachstum weiter nur mit 'Ding groß' möglich. Warteschlange 4 postbar → kein Nachschub.
- 02.01. 18:47: ENTSCHEIDUNG GEÄNDERT – Fehlersuche Teil 5 (Hog Stars) nach ~8 h 349 Reichweite, Skip 35 %, Ø 7,3 s (frische Daten, kein Cache) = bester Reel seit dem Kurswechsel. Drosselung aufgehoben: Fehlersuche wieder 2×/Tag (10:47 + 18:47), solange neue Teile ≥150 liegen; fallen 3 Teile in Folge unter 150, zurück auf 1×/Tag. Teil 6 gepostet (media 18345524929263901), YouTube Teil 6 veröffentlicht (3/3). Teil 10 Ricardo's Auto & Tires (99zzzm, GTADB L3408) gebaut. NEU: GTADB-Fotos direkt laden über https://raw.githubusercontent.com/rolux/gtadb.org/main/map/photos/6/L<nr>,ig.jpg (GitHub ist erlaubt; Liste der Fotos aus map-data.json per Firecrawl). Neue Option hue "only_red" (nur Rottöne, z. B. rotes Auto neben gelbem Graffiti). Lehren: tint only_gray auf beigem Van braucht val_min 0,42/sat_max 0,36 und Box oberhalb des Bodens (sonst grüner Boden), Hintergrund-Laster aus der Box lassen; Leuchte/Fahne ganz umfassen (sonst Rahmenreste); Pylone neben Masten nicht entfernen (Mast-Reste). Achtung Koordinaten: bei Prüf-Ausschnitten Skalierung x/y getrennt rechnen. Weitere Fotos geladen geprüft: L2796 Janak's Garage, L5275 Gator Shack, L3767 Meli Melo – gut für Teil 11-13.
- 02.01. 21:50: Kein Post (21:47 = kein GTA-Slot, Fehlersuche 2×/Tag erledigt, keine Spiele-Reels). YouTube Limit 3/3 bis 03.01. 11:00 TR, keine offenen Entwürfe. Zahlen: Fehlersuche Teil 5 = 354 (Skip 36 %, Ø 7,2 s), Teil 6 nach ~3 h 80 (Skip 41 %) – bei nächsten Läufen prüfen, ob Teil 6 ≥150 erreicht; Teil 1–4 = 103–108; Splatter Vitello 219, Gauntlet 195, Geisterkatze 171. Teil 7 geprüft (-16,3 LUFS, Tonspur ok) = nächster Post 03.01. 10:47. Warteschlange 4 postbar (Teile 7–10) → kein Nachschub.

## ZAHLEN 30.12. abends: auch v2 gescheitert
- 5 v2-Reels (Foto+Stimme+Karte) alle 102–128 Reichweite = wie altes Format. Ab jetzt: nur Themen mit dem Ding groß ab Sek. 0 (z. B. 99zzzi Splattered Vitello, 99zzzj Pizza-Auto), Hook = konkreter Nutzen, max. 23 s. Höchste Priorität: echte PS5-Clips vom Nutzer (queue/0N-clip-*). GTADB legendary-cars-Fotos vorher ansehen – nur wenige zeigen das Auto (L3628, L3169 ja; L3685, L3767, L3801 nein).

## ERFOLGSRECHERCHE 29.12. (Details reports/2026-12-29-erfolgsrecherche.md)
- Erfolgreiche GTA-6-Reels (0,5-5 Mio) zeigen fast alle BEWEGTES GAMEPLAY ab Sekunde 0. Stärkstes Thema: gratis/geheime Autos, dann Waffen, "Did you know", Vergleiche, lustige Momente. Serien mit Teil-Nummer.
- GTA-Nostalgie (Nutzer 29.12.): nur als echter Vergleich – altes Bild aus GTA 5/GTA 4 neben dem gleichen Ding in GTA 6 (Split-Screen), nicht als Text-/Kartenliste.
- Jede Woche (Montag) neu mit vidiq_instagram_tiktok_outlier_search + vidiq_outliers (short) nachsehen, was gerade läuft, und Themen anpassen.

- TON (29.12., Nutzer: "Hintergrundmusik viel zu laut"): Stimme muss klar vorne sein. make_spot_v2 normalisiert die Stimme auf -16 LUFS, Musik ~-32 LUFS und wird unter der Stimme per Sidechain weiter geduckt (~22 dB Abstand). Vor jedem Posten Abstand messen (Stimme vs. Musik ohne Stimme), mindestens 15 dB.

## QUALITÄTSPRÜFUNG – vor jedem Bauen und Posten (29.12., Nutzer: "Lerne zu analysieren, die Fehler zu erkennen und dann den Fehler zu beheben")
Nicht auf Anweisungen warten. Jeder Lauf prüft selbst, ob das, was wir machen, funktioniert, und ändert es, wenn nicht.
1. Zuschauer-Test vor dem Posten: Video mit Ton von vorn bis hinten ansehen (Standbilder alle 2-3 s + Tonspur). Nur posten, wenn ALLES gilt:
   - Sekunde 0 zeigt das echte Ding aus dem Spiel (Ort, Gegenstand, Figur), kein Bild ohne Bezug.
   - Eine Stimme erklärt, was man sieht und warum es sich lohnt (Englisch), deutsche Untertitel laufen mit.
   - Ein fremder Zuschauer versteht ohne Vorwissen: was ist es, wo ist es, was bringt es.
   - Karte nur mit eindeutiger Markierung (große Stecknadel, Namensschild, Spot-Licht, Übersichtskarte).
   Fällt ein Punkt durch: nicht posten, reparieren.
2. Zahlen-Test jeden Lauf (nicht nur montags): Windsor get_data instagram für die letzten 10 Reels (Aufrufe/Reichweite, Saves, Follower). Liegt ein Format bei 5+ Reels unter 200 Reichweite, ist es gescheitert: sofort stoppen, Ursache aufschreiben (reports/), Lösung bauen und dem Nutzer per Meldung sagen, was geändert wurde. Nicht weiter dasselbe produzieren.
3. Warnen statt still weitermachen: Wenn etwas nicht funktioniert oder ein Limit (Credits, Uploads, Rechte) droht, das in der Schlussmeldung als erstes sagen, mit Vorschlag.
4. HAUSSTIMME AB 29.12. ABENDS (Nutzer hat gewählt): kostenlose Kokoro-Stimme "af_nicole", Tempo 1.3 (Nutzer: etwas schneller) → python3 tools/voice_kokoro.py "<Text>" audio/voice/<name>.wav af_nicole 1.3, dann make_spot_v2 mit Feld voice_file (mischt selbst, keine vidIQ-Credits, kein compose). Untertitel-Zeiten: jede Zeile einzeln erzeugen und Längen addieren. Andrea/vidIQ nicht mehr für neue Reels. Die 4 Reels 99zzza-99zzzd sind auf Nicole umgestellt (29.12.).
   Alt: Stimme (29.12., Nutzer will Lucia-ähnliche Stimme): Hausstimme = vidIQ "Andrea" qHkrJuifPpn95wK3rm2A (junge Latina, lockerer Ton), Skript locker mit Slang ("Okay, listen up…", "nobody's cracked it yet"). Nie den Namen Lucia nennen oder behaupten, es sei ihre Stimme; keine Stimme klonen. Vorher: vidIQ (Liam, ~14 Credits + compose ~5) solange Guthaben ≥ 40; darunter kostenlose lokale Stimme tools/voice_kokoro.py (af_heart oder ef_dora, weiblich) + make_spot_v2 Feld voice_file (mischt selbst, keine Credits). Beim Posten: meta.json "voice_video_url" falls vorhanden, sonst Raw-URL des video.mp4 (das dann die Stimme schon enthält).

## Wachstumsplan (ab 21.11.2026)
Ziel: in 30 Tagen die ersten 1.000 Follower auf Instagram, dann Reichweite auf YouTube Shorts aufbauen.

### Kurswechsel 12.12. (Nutzer: "kein Follower-Wachstum, immer dasselbe")
Zahlen 21.11.–12.12.: 91 Reels, 8 Follower. Normale Reels ~110 Reichweite, Skip 55-75 %. Nur 4 Ausreißer >1.000: eigener Gameplay-Clip Hupe/Polizist (1.128, Skip 27 %, Ø 11,4 s), Fitnessstudios-Karte mit Figur vorn (1.166), Bigfoot-Fundort mit Karte (1.161, 19 Saves), Region Grassrivers (1.072). Die Tipp-Listen-Reels (Guide 72-97) liegen alle bei ~90-130 → Format eingestellt.
- Keine neuen Tipp-Listen-Reels (Figurenbild + 6 Textzeilen) mehr produzieren. Vorhandene Ordner 90-97 nur noch als Lückenfüller.
- Vorrang: 1) eigene Gameplay-Clips des Nutzers (bester Wert), 2) "geheimer Ort / wo finde ich X" mit Karte + Figur vorn (Bigfoot/Fitness-Muster), 3) Regionen-Reels.
- Fremde YouTube-/TikTok-Videos werden NICHT verwendet, auch nicht ohne Stimme (Urheberrecht des Aufnehmenden, Content-ID/Duplikat-Erkennung drückt Reichweite oder sperrt Konto).

### Eigene Clips (15.12.)
- Neue Gameplay-Clips des Nutzers liegen als queue/0N-clip-* (sortieren vorn) und gehen in den GTA-Slots 10:47/18:47 vor allem anderen raus. Werkzeug: tools/make_user_clips2.py (beliebige Auflösung).

### Tagesplan Instagram (ab 12.12.: 2 Posts statt 4)
- 10:47 und 18:47: je ein Reel nach obiger Rangfolge.
- 14:47 und 21:47: nichts posten – nur Kommentare beantworten und Nachschub im neuen Format bauen.
### Spiele-Werbung (ab 14.12., Nutzer: "Fang direkt mit allem an")
- Eigene Spiele "Global Fighters Elemental" (queue/*z-spiel-gf-*) und "Lumi Fly" (queue/*z-spiel-lf-*) haben jetzt Vorrang beim Posten.
- Instagram: 14:47 und 21:47 je ein Spiele-Reel (abwechselnd GF/LF, älteste zuerst); 10:47 und 18:47 weiter GTA nach Rangfolge, fehlt passender GTA-Reel → Spiele-Reel.
- YouTube: pro Tag 1 Spiele-Short direkt über Windsor (connector youtube, account 111535, upload_video, public, category 20, made_for_kids false) – Windsor-Gratisplan erlaubt nur 1 Upload/Tag. Weitere über vidIQ: Nutzer hat am 14.12. dauerhaft Ja gesagt ("Ja immer") → Entwürfe direkt veröffentlichen (max. 3/Tag, Reset Mitternacht Pacific).
- 15.12. Nutzer: "mach auch weiter mit den Videos von globalfighter und lumifly" → Spiele-Reels weiter täglich posten (Instagram 2×, YouTube 1× über Windsor).
- 17.12. Nutzer: Spiele-Reels (GF + Lumi Fly) waren stumm – "das geht so nicht". JEDES Reel braucht Ton: vor dem Posten mit ffprobe prüfen, ob eine Tonspur da ist; fehlt sie, audio/levelup_vicecity_synthwave.mp3 drunterlegen (loudnorm -14 LUFS, kurzes Aus-Fade). Alle 13 ungeposteten Spiele-Reels am 17.12. nachvertont (GF ab Sekunde 24 des Tracks, LF ab 0).
- ACHTUNG (17.12.): Die Banner-Videos (playstore_video_url) der ungeposteten Spiele-Reels wurden am 16.12. aus der stummen Fassung gebaut. Vor dem Posten Banner neu mit Ton bauen: vidiq_compose (vertical, Szene = alte playstore_video_url, keepNativeAudio false, music = Raw-URL audio/levelup_vicecity_synthwave.mp3, GF trimStartSeconds 24 / LF 0, fadeMs 800, captions none, targetLufs -14; ca. 4 Credits), neue URL in meta.json eintragen, alte als playstore_video_url_silent behalten. Erledigt: 99zc England, 99zd Shade, 99ze Japan.
- Wenn die Spiele-Reels aufgebraucht sind: neue aus den Spiel-Assets bauen (andere Helden/Accessoires, Highscore-Challenges).

### Play-Store-Verlinkung (ab 16.12., Nutzer: "ohne direkten Link macht es keinen Sinn")
- Store-Seiten (Entwickler Blackhome): Lumi Fly https://play.google.com/store/apps/details?id=com.lumifly.game · Global Fighters Elemental https://play.google.com/store/apps/details?id=com.globalfighters.elemental
- Instagram erlaubt KEINE klickbaren Links im Reel oder in der Caption, YouTube keine klickbaren Links in Shorts-Beschreibungen. Klickbar nur: Instagram-Bio-Links, Story-Link-Sticker (nur in der App), YouTube-Kanal-Links.
- Jedes Spiele-Reel bekommt unten ein Banner: App-Symbol + offizielles "Get it on Google Play"-Badge + "LINK IN BIO" (gelb). Gebaut mit vidiq_compose (Overlays mit den Play-CDN-URLs, ca. 5 Credits). GF-Banner y=0.755, LF-Banner y=0.765 (Box 0.92×0.095, Icon 0.13 breit, Badge 0.40 breit).
- Fertige Banner-Videos stehen in meta.json unter "playstore_video_url". **Beim Posten (Instagram und YouTube) diese URL statt der Raw-GitHub-URL verwenden.** Fehlt sie, Banner-Video zuerst bauen.
- Caption von Spiele-Reels beginnt mit "👉 Gratis-Download: Link in Bio!" und nennt die Store-URL ausgeschrieben; YouTube-Beschreibung enthält den direkten Store-Link (https://...).
- Nach dem Posten eines Spiele-Reels einen eigenen Kommentar mit "📲 Link in Bio → Google Play" setzen (create_comment).

### Orte immer auf der Karte markieren (21.12., Nutzer: "immer alles auf der Karte markieren und nicht nur beschreiben, das bringt ja nichts")
- Jeder Beitrag, der Orte nennt (Läden, Fundorte, Easter Eggs, Garagen usw.), zeigt sie als Markierung auf der Leonida-Karte des Nutzers (assets/maps/leonida_karte_nutzer.jpg), nicht nur als Text. Vorlage: tools/make_ufo.py / make_ghostship.py (pulsierender Punkt + Name). Positionen: Pins aus https://www.playwithmuteeb.com/map-data.json (6.700 Orte mit x/y, per Firecrawl rawHtml laden) mit assets/maps/leonida_kalibrierung.json auf die Nutzer-Karte umrechnen; Beispiel assets/maps/kleidung_pins.json + tools/make_kleidung_map.py. In der Caption "Markierungen ungefähr".
- Ungepostete Reels ohne Karte, die Orte nennen (94 Tiere, 97 Impound), vor dem Posten mit Karte neu bauen (93 Friseur erledigt 21.12., tools/make_friseur_map.py); 95 Speichern/96 Wechsel haben keine festen Orte und dürfen so raus.

### STOPP Karten-Format (29.12., Nutzer zum Monument-Short: "da versteht man überhaupt nichts, da ist keine Information, man weiß nicht, was du meinst")
- Reels aus tools/make_secret_spot.py (Figurenbild ohne Bezug + Karte + kleine englische Textkarten) NICHT mehr posten und NICHT mehr auf YouTube veröffentlichen. Ungepostete Ordner 99zzs-99zzx haben HOLD.
- Offene YouTube-Entwürfe in queue/youtube_drafts.md sind dasselbe Format → nicht veröffentlichen, bis der Nutzer über das neue Format entschieden hat.
- 29.12. Nutzer: Jedes Video braucht eine Sprecherstimme, die erklärt (keine Roboterstimme), am besten Englisch + deutsche Untertitel; Karten nur mit eindeutigen Markierungen. Fremde YouTube-/TikTok-Clips weiterhin NICHT (siehe Kurswechsel 12.12.).
- Werkzeug: tools/make_spot_v2.py (Konfig tools/spots_v2.json, Feld subs = deutsche Untertitel mit Zeiten) → Raw-URL pushen → vidiq_voiceover_generate (Stimme Liam TX3LPaxmHKxFdv7VOQHJ, ~14 Credits) → vidiq_compose (Szene = Raw-Video, keepNativeAudio true, voiceover = mcpJobId, captions none, ~5 Credits) → URL als voice_video_url in meta.json, beim Posten diese URL verwenden. Kosten ~19 Credits/Reel, Gratis-Guthaben 150/Monat.
- Neues Format (Vorschlag, wartet auf Nutzer): Sekunde 0 zeigt das echte Ding im Spiel (GTADB-Foto des Ortes, Feld "ph" in map-data.json, Lizenz CC BY 4.0 → "Foto: GTADB" einblenden), ein Thema pro Reel, große Schrift, Sprecherstimme, Karte nur kurz als Wegweiser.

- 29.12. abends: Erste v2-Reels gebaut und postbereit: 99zzza Leuchtturm-Geister, 99zzzb Geisterkatze Grayson, 99zzzc Meteorit Tallaloko, 99zzzd Devil's Rope Gauntlet (ersetzen die pausierten Themen Spuk/Meteor/No-Tracker). 99zzy Monument-v2 gepostet.
- ACHTUNG Fotos: In map-data.json zeigen "ph"-Links mit Ordner /photos/5/ auf GTA-V-Bilder (falsches Spiel!) – nur /photos/6/ (GTA 6, 3840x2160) verwenden und jedes Foto vorher ansehen. Fotos L2899 o. ä. können Kartenbilder sein.
- Zahlen-Test: Windsor-Lesen geht wieder (29.12.: YouTube-Konto 111535 in Windsor abgewählt, Gratisplan = nur 1 Konto = Instagram). YouTube NUR noch über vidIQ, nicht mehr über Windsor upload_video. Kein zweites Konto bei Windsor auswählen!

- 30.12. 14:47: Standbild-Fehler behoben – make_spot_v2 schneidet jetzt alle ~3 s auf einen anderen Bildausschnitt (schneller Zoom/Schwenk, kurzer Blitz am Schnitt; optional "extra_photos"/"shots" in spots_v2.json). 99zzzc-99zzzf neu gerendert, 99zzzg Martha-Pistole neu. GTADB-Fotos vorher auf Größe prüfen (L2453 Apollo nur 1224x600 → unscharf, nicht verwenden). map-data.json nur über Firecrawl (Host im Netz gesperrt).

### YouTube: Ja für immer (28.12.2026)
- Nutzer: "Hier und jetzt gebe ich dir ein ja für immer bei Youtube Videos, reels etc." → YouTube-Entwürfe ohne Rückfrage veröffentlichen (vidiq_social_post_publish).
- vidIQ-Gratis: 3 Uploads pro Pacific-Tag (Reset 0:00 PT = 9:00 MEZ / 11:00 TR), gezählt beim Veröffentlichen. Jeder Durchlauf: offene Entwürfe aus queue/youtube_drafts.md ("wartet auf Veröffentlichung"), älteste zuerst, so lange veröffentlichen, bis das Tageslimit erreicht ist; vorher publishAt per draft_update auf ≥10 Min. in der Zukunft setzen. Status in youtube_drafts.md auf "veröffentlicht <Datum>" ändern.
- Ältere Entwürfe vor dem 23.12. (Guide-Listen-Format, eingestellt) nur veröffentlichen, wenn keine neueren mehr warten.

### Jeder Durchlauf zusätzlich
- Ordner mit einer Datei HOLD nicht posten (Nutzer will vorher sehen); erst nach seinem Ja HOLD löschen.
- Nutzer-Uploads mit Sex-/Nacktszenen (z. B. Duschszene Jason/Lucia) nicht posten: verstößt gegen Instagram-/YouTube-Regeln und ist Rockstar-Zwischensequenz.
- Keine automatische Story (siehe Abschnitt Stories).
- Auf alle echten Kommentare antworten, möglichst mit Gegenfrage (bringt mehr Kommentare).

### Jeden Montag (erster Durchlauf der Woche)
- Mit Windsor get_data (instagram) Aufrufe, Reichweite, Saves, Shares und Follower der letzten 7 Tage holen.
- Die 3 besten Beiträge bestimmen; deren Thema/Format für die neue Woche öfter verwenden, die 3 schwächsten Formate seltener.
- Ergebnis kurz in reports/<datum>.md festhalten und dem Nutzer melden.

### Hooks (erste Sekunde)
- Frage oder Zahl: "Diese 10 Songs …", "Das wusstest du nicht über …", "Alle 6 …"
- Großer Text oben, Bewegung ab dem ersten Bild, 12-20 s Länge, Ende mit Frage + "Folgen für Teil X".

### Serien-Plan (je Serie mehrere Teile, nummeriert)
1. GTA 6 Radio – alle Sender (ca. 20 Teile)
2. Figuren-Steckbriefe (8 Teile)
3. Regionen einzeln (6 Teile)
4. "Wusstest du?" Fakten zu GTA 6 (nur belegte Fakten)
5. Tipps für den Start / Geld verdienen (nur belegte Fakten)
6. Umfrage-Karussells ("Welcher Sender ist der beste? 1-7")

### Hashtags
12-15 pro Beitrag: 4 große (#gta6 #gtavi #gaming #gamer), 5 mittlere (#gta6radio #vicecity #gta6music #gamingdeutschland #ps5), 4 spezielle zum Thema.

## Material vom Nutzer
- Gameplay-Videos und Fotos: Ordner LevelUp auf dem Desktop des Nutzers (videos/, fotos/); Fotos liegen auch in assets/fotos_nutzer (Liste in README dort). Vom Nutzer gelieferte Karten/Screenshots verwenden, nicht selbst nachzeichnen.
- Aktueller Suchtrend (Nutzer, 22.11.): Mandy – viele suchen nach ihr. Mandy-Reel/Steckbrief einplanen (Titelbild: mandy_portrait.webp).
- Videos: Originalton behalten, wenn er zur Pointe gehört (Hupe, Dialoge); deutsche Spieluntertitel mit englischen überdecken; Szene bis zum Ende zeigen, nicht mitten in der Action abschneiden. Hook-Text muss genau zur Szene passen.

## Guide-Themen (was Spieler gerade suchen) – nach und nach umsetzen
Jedes Thema vorher mit Firecrawl recherchieren (mind. 2 seriöse Quellen: IGN-Wiki, gtabase, Red Bull, Polygon, G2A, Insider Gaming). Quellen im Footer nennen. Werkzeug: tools/make_carousel.py (Karussell) oder tools/make_radio.py-Stil für Reels.
- [x] Polizei loswerden (queue/07)  - [x] Schnell Geld je Kapitel (queue/08)
- [x] Bigfoot-Fundort mit eigener Karte (queue/13)
- [x] Wo kann man was ausrauben (queue/59 Läden, queue/60 Juweliere & Banken; Karte mit Überfall-Orten noch offen)
- [x] Wo kauft man Masken / Kleidung für Überfälle (queue/57 Masken, queue/58 Style)
- [x] Alle Fitnessstudios auf der Karte (queue/34a, Karte vom Nutzer)
- [x] Die schnellsten Autos (queue/51, Top 5 nach Speed-Wert)
- [x] In welchen Autos kann man Sachen lagern (queue/49 Kofferraum, queue/50 Loadout)
- [x] Outfit-Tipps: Heat senken (queue/54); Kleidungsläden & Looks (queue/92)
- [x] Erste Dinge, die du tun solltest (queue/47, 5 Tipps)
- [x] Geheime Geld-Verstecke: Tresor-Codes (queue/62); weitere Codes + Stat-Boosts (queue/63) – mehr möglich
- [x] Beste Waffen und wo man sie bekommt (queue/53, 4 legendäre)
- [x] Cheats Teil 1 (queue/68), Teil 2 Fahrzeug-Cheats (queue/69), Teil 3 Chaos-Cheats (queue/70); weitere Codes, sobald Quellen sie bestätigen
- [x] Fehler, die Anfänger machen (queue/52)
- [x] Jagd (queue/90), Tuning-Shops (queue/91)
- [x] Abschlepphof/Impound (queue/97)
- [x] Geheime Radiosender The Vault + Sniper of La Perle (queue/98, neues Format Figur + Karte, tools/make_secret_radio.py)
- [x] Vice-City-Portal/Tommy-Outfit (queue/99, tools/make_portal.py)
- [x] Geisterschiff/Cursed Knife (queue/99-ort-geisterschiff-reel, tools/make_ghostship.py)
- [x] UFO-Haus Ambrosia (queue/99zq, tools/make_ufo.py)
- [x] Funkturm-Osterei (queue/99zs, tools/make_tower_egg.py)
- [x] Jetski-Hund (99zt), Dexter-Wohnung (99zu), Belville-Haus (99zv), Riesenkrabbe (99zw), Pferde-Monument (99zx) – tools/make_secret_spot.py + tools/secret_spots.json (neue Orte dort eintragen)
- [x] Red Dead (99zy), Paul-Walker-Auto (99zz), Vice City 2002 (99zza) – 23.12., make_secret_spot.py
- [x] Jasons Haus: Michaels Boot + GTA-4-Memoiren + Body Copy (99zzb), ASS-MAN-Kennzeichen (99zzc) – 23.12., make_secret_spot.py
- [x] Dolores die Schlange (99zzd), '96 Infernus in der Polizeigarage (99zze) – 24.12., make_secret_spot.py
- [x] Gratis-Panzer Bunker mit 3 Codes (99zzf), 6 Flaschenposten (99zzg) – 25.12., make_secret_spot.py (neu: Optionen center/save_y in secret_spots.json)
- [x] SOS-Insel (99zzh), 7 Tauchspots/41 Schätze (99zzi) – 25.12., make_secret_spot.py (neu: card_y/question_y)
- [x] Randys Wunschliste Vitello + Furia (99zzj), Rotes Lagerhaus Apollo Aggregates Kapitel-1-Geld (99zzk) – 25.12., make_secret_spot.py
- [x] Papagei-Geldversteck Three Sheets Liquor (99zzl), Gary der Alligator mit Hut (99zzm) – 26.12., make_secret_spot.py
- [x] 2 Gratis-Waffen Permit Keys: Assassin Nipper .38 + Smuggler Gorse 425 (99zzn) – 26.12., make_secret_spot.py
- [x] 3 Gratis-Luxusuhren: Domestobot, Hund Ocean Beach, Flughafen-Fundbüro (99zzo) – 27.12., make_secret_spot.py (weitere 32 Uhren in map-data cat luxury-watches)
- [x] 3 Geld-Jobs ohne Überfall: Moses, Demolition Derby, Pilot Pete (99zzp) – 27.12., make_secret_spot.py (key jobs)
- [x] Meteoriten (99zzt), Geldautomat abschleppen (99zzu), Gratis-Geld Key Lento: Briefkasten/Donnie/Kenton (99zzv) – 28.12., make_secret_spot.py (keys meteor/atm/keylento)
- [x] 3 Autos ohne Tracker: Royal Ruby/Purple Drank Emerus, Bourbon Windsor (99zzw), Kapitel-1-Verpassbares: Gun-Nut-Haus, Ring the Bell, Manatee Motel (99zzx) – 29.12., make_secret_spot.py (keys notracker/keylento2; map-data cats no-tracker-cars, missables)
- [ ] Weitere "geheimer Ort"-Ideen (Crab Lab = 99zw schon erledigt, Russo-Bunker überschneidet sich mit 99zzf): Kentons Wracks einzeln mit Schatzliste, weitere einsame Inseln (gta6smash), Legendäre Waffen (map-data cat legendary-guns), weitere Randy-Autos mit Koordinaten (map-data cat randys-cars), Gold Rope Infernus Ambrosia; Briefkasten Jasons Haus ($8.880, Kapitel 1), Jasons PlayStation (playwithmuteeb map-data, zweite Quelle suchen)
- [x] Friseure & Salons (queue/93), Tiere streicheln (queue/94), Speichern (queue/95), Jason/Lucia wechseln (queue/96)
- [x] Trophäen/Platin-Tipps (queue/85), Ultimate Edition (queue/86), GTA+ (queue/87), Helikopter/Flugzeuge (queue/88), Heilen/Schutzweste (queue/89)
- [x] Häuser/Garagen (queue/79), Handy-Apps (queue/80), Autos klauen (queue/81), Boote & Jetskis (queue/82), Tattoo-Studios (queue/83), Freizeit-Aktivitäten (queue/84)
- [x] Sammelkarten (queue/71), 5 frühe Autos (queue/72), Criminal Profile (queue/73), Film-Easter-Eggs 2 (queue/74), Spuk-Orte (queue/75), Nebenmissionen (queue/76), Einstellungen (queue/77), Fahndungssterne 1-6 (queue/78)
- [x] Angeln: Grundlagen (queue/07a) und Köder je Fisch (queue/07b) – Recherche in assets/research_angeln.md
- [ ] Angeln weiter (Teil 3 mittlere Köder = queue/61; Teil 4 Süßwasser = queue/64; Teil 5 Candy-Cane-Köder + Cal-Aufgabe = queue/66) (Idee vom Nutzer): Reels je Gewässer/Region mit eigener Karte ("Diese 5 Fische fängst du am Steg"), Cal-Aufgabe Parrotfish > 2 lbs, Candy-Cane-Köder finden, Angel-Trophäen; YouTube-Video "Alle 35 Fische" sobald eigenes PS5-Gameplay (assets/gameplay/) da ist
Keine Story-Spoiler (Ende, Wendungen, wer stirbt).

## Marke
- Logo: assets/brand/logo_original.jpg, rund: logo_round.png. Wasserzeichen: assets/brand/watermark.png (freigestellt) – die Werkzeuge setzen es automatisch klein oben rechts (Karussell) bzw. unten rechts (Reel).
- Farben aus dem Logo: Neon-Blau #3aa0ff, Violett #9b5cff auf Schwarz.
- TikTok (vidIQ, Konto _000ejh3OGTgMfOV8PtQByN_q5R4SnQb95t0): Einstellungen vom Nutzer festgelegt – öffentlich, Kommentare an, Musikbestätigung akzeptiert. Videos wie bei YouTube als Entwurf anlegen (gleiches Ja nötig).

## Verlinkung (immer!)
Jede Caption/Beschreibung auf jeder Plattform endet vor den Hashtags mit:
📲 Alle LevelUp-Kanäle:
YouTube: youtube.com/@levelupplay2026
TikTok: tiktok.com/@levelupplay2026
Instagram: instagram.com/levelupplay2026
Bei YouTube die Links mit https:// schreiben (dort klickbar). Im Reel-Abspann/letzten Karussell-Bild "@levelupplay2026 auf YouTube, TikTok & Instagram" einblenden.
- Offen: YouTube-Shorts Radio Teil 2-7 wurden vor dieser Regel erstellt. Sobald sie öffentlich sind, Beschreibung mit vidiq_update_video um den Verlinkungs-Block ergänzen (Teil 1 ist erledigt). Danach diese Zeile löschen.

## Hook-Regeln (ab 22.11., nach Auswertung: 63-69 % wischen in 3 s weg)
- Erstes Bild = Bewegung oder Action, nie ein statischer Titel. Gameplay-Clips des Nutzers (queue/clips) haben immer Vorrang vor Grafik-Reels.
- Text in Sekunde 0: max. 6 Wörter, provokant/neugierig ("Niemand weiß, dass das geht", "Das ist illegal gut").
- Länge 7-12 s, Ende geht nahtlos in den Anfang über (Loop).
- Radio-Reels: ersten Song + Szene sofort zeigen, keinen Vorspann.
- Jede Woche testen: 2 Hook-Varianten desselben Clips (eine als Trial Reel).
- Figuren zuerst (ab 29.11., mit Nutzer abgestimmt): Gibt es ein starkes Bild mit Figuren (Gesichter, Vorher/Nachher, Action), kommt es in Sekunde 0, Karte/Grafik/Liste erst danach. Text nur unter oder über dem Bild, nie aufs Gesicht. Beispiel: queue/34a-guide-fitness. Gilt nur, wenn das Bild zum Thema passt – kein Köder ohne Bezug.

## Sprachen (ab 22.11., Wunsch des Nutzers)
- Text IM Video/Bild: Englisch (versteht das größte Publikum), kurz.
- Caption dreisprachig: erste Zeile Deutsch, dann 🇬🇧 Englisch, dann 🇹🇷 Türkisch (je 1-2 Zeilen), danach Rest + Verlinkungsblock "📲 Alle LevelUp-Kanäle / All channels / Tüm kanallar:".
- Hashtags gemischt: #gta6 #gtavi plus 2-3 türkische (#gta6türkiye #oyun #oyuncu) und englische.

## Stories (geändert 22.11.)
Über die Schnittstelle kann eine Story weder einen Beitrag "teilen" noch einen Link-Sticker haben – Zuschauer können nicht zum Beitrag springen. Deshalb KEINE automatischen Bild-Stories mehr posten. Stattdessen in der Schlussmeldung den Nutzer erinnern: neuen Reel in der App mit "Teilen → Zu deiner Story hinzufügen" teilen (1 Tippen, dann ist er anklickbar).
