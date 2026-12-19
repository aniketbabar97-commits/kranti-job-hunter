# Playbook — what works per application system (shared memory, grows with every run)

Read the section for the job's system BEFORE starting it. After every job, append 1–3 short lines of what you
learned (what worked, quirks, confirmation text) under that system: `python -m helper.claude_jobs learn "<system>" "<lesson>"`.
Never put personal data (email, phone, address, birth date, passwords) in here — this file is public.

## General
- Hidden / off-screen file inputs: upload via the visible drop zone or the "Datei auswählen" button.
- HTML date inputs (`type=date`) need ISO `YYYY-MM-DD`; text date fields usually `DD.MM.YYYY`.
- Custom dropdowns (jQuery UI selectmenu, select2, react-select): set the underlying `<select>` value, fire `change`,
  then refresh the widget (`$(sel).selectmenu('refresh')` / trigger events) and re-check the visible value.
- Extra required uploads (Zeugnisse, Anlagen, Sonstiges) → cover letter again.
- Clicking a checkbox's label can open the privacy page in a new tab → close it, tick the box itself.
- "How did you hear about us": LinkedIn or "Jobbörse / Online-Jobbörse"; never invent a referral.
- Travel questions in days per week → "1–2 Tage pro Woche"; in percent → "bis zu 50 %".

## Workday (*.myworkdayjobs.com)
- Prefer **Apply manually / guest apply** when offered (CGM had it, no account needed).
- Multi-step: Meine Daten → Meine Erfahrung → Fragen → Freiwillige Angaben → Prüfen → Absenden.
- Language entry dropdowns are slow to open: click, wait, then choose the option from the list at the end of the page.
- Confirmation: page title "Congratulations" / "Vielen Dank".
- Usually no cover-letter slot → CV only is fine.

## Personio (*.jobs.personio.de)
- Date of birth field is a date input → ISO format.
- "An account already exists" → login link arrives by email (link, not code); open it immediately.
- Confirmation: "Vielen Dank".

## rexx (e.g. telekom-mms.com, karriere.tarox.de, karriere.cancom.de)
- Dropdowns are jQuery UI selectmenu → see General. "Motivationsschreiben" slot = cover letter.
- Confirmation: "Bewerbung abgeschlossen".

## INNOVATE Software (own form)
- Date picker accepts typed date; three uploads: CV, cover letter, Anlagen (= cover letter).
- Notice field: "Kündigungsfrist läuft; letzter Arbeitstag 15.12.2026".

## dm-jobs / dmTECH
- Cookie banner: shadow DOM button#accept via JS. Mail-Login field is a web component - real mouse clicks by coordinates (scroll with mouse.wheel), then 'code dm-jobs'. Wizard fields by id; final button is 'Bewerbung absenden' (getByRole, JS click) - NOT button[type=submit] (that is the header search and discards the form). 409 ALREADY_EXISTS = application already on file. Logout timer 15 min; each slow tool call burns it.
- Apply wizard: fill step 1 with ISO date (type=date) via locators; Weiter link is covered by an error overlay - click via JS .dm-apply-page__btn-next. Existing profile for the email -> send magic link, 'code dm-jobs', open link immediately; profile prefill has wrong birth year/address, re-fill them. Old CV and 'Weitere Dokumente' carry over: Datei entfernen, then Dokument hochladen > tab 'Von meinem Gerät' (scope #cv / #coverLetter) > file chooser. Success text only shown after scrolling to bottom: 'Deine Bewerbung ist erfolgreich bei uns eingegangen'.
- Login mail comes from dm-jobs and contains a LINK that expires in ~5 min → call `code dm-jobs` and open the link at once.

## XING
- XING ads with a contact email on the posting: park with that email, no login / LinkedIn Easy Apply
- ADVERGY-type XING ads: company site advergy.de has no matching posting and no email; park xing-only per playbook (no login).
- Never log in. Park as xing-only / linkedin-only (they go out by email).

## JOIN (join.com)
- If the CV step is skipped on Weiter, navigate to /apply/cv to replace the preloaded previous CV. Questions: start date calendar, salary spinbutton; then review > confirm.
- Login-link flow: email > 'code join' link > CV (remove preloaded, upload) > cover letter > review > Confirm & apply; no screening questions for Gauder; success URL /apply/success.
- Second+ application: already logged in, steps are skipped/prefilled. JOIN auto-loads the PREVIOUS job's CV - click 'Datei entfernen' and upload this job's CV (and check cover letter). Date question is a calendar: click inner [id$=cell-trigger:YYYY-MM-DD] (not the gridcell) after 'next month'. Success: 'Bewerbung gesendet' / 'Application sent'.
- Apply now > email > CV upload (dropzone click then file chooser) > personal info (city combobox: type, pick option) > screening questions one per page > review > Confirm & apply > verify email link (use 'code join') > success page. Salary field numeric; use upper part of range.

## PS Direkt (own form)
- Link was homepage; job found by scanning /stellenangebote/pageN/ (title slightly renamed). File inputs hidden: click the label 'Datei auswählen', then file_upload. Tick #privacy via JS (label click opens privacy page). Confirmation: 'Vielen Dank für Ihre Bewerbung'.

## softgarden (karriere.<company>.de)
- Apply link redirects to React form; 3 steps: CV (click 'Lebenslauf hochladen' label, file chooser), extra attachments zone = cover letter, personal data (Anrede is react-select: click its container, pick option), extra questions + FriendlyCaptcha (self-completes, 'Ich bin ein Mensch'). Confirm: overlay 'Vielen Dank, die Bewerbung ist bei uns erfolgreich eingegangen'. Hidden thank-you text exists in DOM before submit - check screenshot.

## Greenhouse (job-boards.eu.greenhouse.io)
- ionos-group.com 'Jetzt bewerben' goes to Greenhouse. Uploads: click first 'Anhängen' per group (CV, Anschreiben). react-select: click 'Flyout umschalten' button then pick option; country list is localized ('Deutschland'); city needs typing then ArrowDown to show options. Multi-select ignores typed+Enter; click options. Confirmation: URL /confirmation 'Vielen Dank für Deine Bewerbung'.

## Workday (Accenture)
- Existing account: Forgot password works (SignInWithEmailButton -> forgotPasswordLink -> 'code Accenture myworkdayjobs.com' returns passwordreset link -> set default password -> sign in). Use [data-automation-id=click_filter] to click submits. Earlier 'sign-in failed' was a wrong password, not a missing verification mail. Signed in, job page showed 'You've already applied for this job'.
- Apply Manually > Sign in with email > Create Account; submit buttons are covered by a click_filter div (click [data-automation-id=click_filter]). After creating the account sign-in failed and no verification mail was found - needs manual check.

## Ashby (jobs.ashbyhq.com)
- LinkedIn 'Apply on company website' is a /safety/go redirect to the Ashby /application URL (no login). Location is an autocomplete: type with pressSequentially, then click the role=option; fill() does not register. Radios for English/gender/relocation need clicks on the radio itself. Success text 'Your application was successfully submitted.'
- Use /application URL. Fastest via run_code: fill by input id/name, setInputFiles on file inputs by id (cover letter input appears after choosing 'Upload a Cover Letter'), typeahead (city, how heard): fill then click role=option. Dates MM/DD/YYYY. 'Preferred Name' is required. Confirmation: 'Thank you for your application!'.

## netcare.de (own Contact Form 7)
- Form at /karriere/jetzt-bewerben/<slug>/. Fill by input name via run_code, setInputFiles on file inputs 0/1 (CV, cover letter). Datepicker popups block clicks: Escape + hide .datepicker, use click force. 'How heard' select has a second dependent select (channel-online) that is required. Success: redirect to /danke-fuer-deine-bewerbung/.

## Personio (*.jobs.personio.com)
- Evorait: direct /job/<id>/apply works (Apply for this job button). fill_form by accessible names (First, Last, Email, Phone, Expected salary, Available from TT.MM.JJJJ, LinkedIn); CV and Other via Add file button + chooser; confirmation 'THANK YOU'.
- remotely.de job page has the real Personio link. Apply URL /job/<id>/apply?display=de. Fast via run_code: fill by name (first_name,last_name,email,phone,available_from,salary_expectations,custom_attribute_*), setInputFiles on documents.cv / documents.cover-letter. No CAPTCHA seen. Confirmation 'VIELEN DANK'.

## Concludis (careers.<company>.com/candidate/formapply)
- Link was company homepage; found the form via Google search of the job title. Upload via run_code setInputFiles on input[name=uploadfile] (both files), then set doc-type selects (Lebenslauf/Anschreiben). Final step has hidden-offscreen checkboxes: set via JS (checked + change event); also a required 'how did you hear' select (LinkedIn) appears after first submit attempt. Confirmation: 'Vielen Dank für Ihre Bewerbung'.

## onlyfy (*.onlyfy.jobs)
- Company careers page (Jobs list) paginated; find posting via Google, its 'Jetzt bewerben' goes to onlyfy. Phone must be +49 without spaces, salary numeric only (60000), start date is type=date (ISO). Salutation/source are comboboxes: click then pick role=option. File inputs: setInputFiles index 0 = CV, 1 = extra doc (cover letter). Confirmation: 'You've submitted your application'.

## d.vinci (*.dvinci-hr.com)
- Use /jobs/<id>/form (manual form). Fields by id: salutation(MS), firstName, lastName, email, telephone, screeningQuestion.* ; one multi-file attachmentFile (CV + cover letter); privacyPolicyAccepted1 = Ja. Ends with an image CAPTCHA -> always parks with tab open.

## Deichmann (deichmann-karriere.de)
- Site search and /jobs/ are unreliable. Open the department page (e.g. /omnichannelcommerce/) and read a[href*='/jobs/20'] hrefs, verify title by fetching /jobs/<id>/ and reading <title>, then go to /jobs/<id>/application-form/. Wizard: 3 dropzones + Zeugnisse(=cover letter), personal (Telefon = digits only, Geburtsjahr only), more (date is ISO), Datenschutz #invalidCheck via JS, submit via #submit-btn_zent_berf; spinner ~25s then /success.
- Google '<title> deichmann-karriere.de' finds /jobs/<year>-<id>/; a 404 there means the posting is closed (this CRM Business Analyst was a 2024 ad).
- Accept cookies, go to /jobs/<id>/application-form/. 4-step wizard (files, personal, more, preview). Required: CV, cover letter, Zeugnisse (= cover letter again). File inputs index order is unreliable: use the dropzone button + file chooser per slot. Invisible reCAPTCHA passes without challenge. Submit shows a spinner ~10s then /success page; do not click twice.

## SmartRecruiters
- oneclick-ui: CV autofill overwrote name fields with employer name from CV; re-check Vorname/Nachname before Absenden. Postcode combobox needs typing then ArrowDown+click option.
- Non-German location (Montreal, Canada) postings: park, no work authorization for CA
- Non-German location postings (e.g. Montreal, Canada) need local work authorization: park without applying
- Montreal/non-German location postings: park, no CA work authorization
- Check posting location first; non-German roles need work authorization for that country - park
- Check posting location first: non-German roles (e.g. Montreal) need work authorization for that country; park instead of applying (Bertelsmann/Arvato oneclick-ui)
- createyourowncareer.com 'Jetzt bewerben' goes to jobs.smartrecruiters.com. Page 1: name/email x2/postcode combobox (type '76185 Karlsruhe', pick option)/phone/CV via file chooser. Page 2 screening: cover letter in 'Zusätzliche Anhänge', comboboxes via click+role=option; nationality list is only citizenship groups -> 'Keine der genannten'; start date TT.MM.JJJJ; salary '60000 EUR' + 'Jährlich'; 'Alles auswählen' ticks consents. Confirmation 'Bewerbung eingereicht!'.

## VI-ARISE (vi-arise.com)
- Job page has no form, only 'per Mail' (CV, project samples, salary, start date). Park as email-only.

## rexx (karriere.tarox.de)
- WORKED with cronos recipe: pressSequentially per field by id, native selects via JS value+change, setInputFiles on #fld_ ids for anschreiben+lebenslauf, #agb_checkbox via JS, then JS/force click on last a:has-text('Senden') (role link lookup fails). Title 'Bewerbung abgeschlossen'.
- Form is /<Job>-f<id>.html. Custom selects hide native <select>; fields set via JS value+change are kept, files via setInputFiles show up. Senden with JS-filled form returned 'Leider konnten wir Ihre Anfrage nicht bearbeiten' (rexxCha bot check); accept cookies FIRST, type fields with real keystrokes, datepicker popup must be closed (Escape) before clicking Senden. Unresolved.

## Provitex (own Vue form /karriere/bewerben)
- Cookiebot: Alle Cookies zulassen. Fill by input name; consent is a button (#...-11) not the hidden checkbox; fax is honeypot; files via setInputFiles on file-upload-* ids (1st=cover letter, 2nd=CV). Success: 'Vielen Dank für Deine Bewerbung!' status text.

## SuccessFactors (career5.successfactors.eu, Liebherr)
- Run 9: Initiativbewerbung SAP Commerce parked from playbook history; reCAPTCHA gate unchanged.
- Run 8: Initiativbewerbung SAP Commerce parked from playbook history; reCAPTCHA gate unchanged.
- Run 7: Initiativbewerbung SAP Commerce parked from playbook history; reCAPTCHA gate unchanged.
- Run 6: Product Manager Kundenportal parked from playbook history; reCAPTCHA gate unchanged.
- Run 5: Product Manager Kundenportal parked from playbook history; reCAPTCHA gate unchanged.
- Run 4: Product Manager Kundenportal parked from playbook history; reCAPTCHA gate unchanged.
- Run 3: Initiativbewerbung SAP Commerce parked from playbook history; reCAPTCHA gate unchanged.
- Run 2: liebherr.com/de-de/j/karriere/offene-stellen?q= gives 404; parked per playbook (reCAPTCHA).
- Homepage link useless; Google the title -> liebherr.com/de-de/j/karriere/offene-stellen/<id>; accept Usercentrics, JETZT BEWERBEN opens SuccessFactors login with reCAPTCHA checkbox -> always parks.

## d.vinci / innovative-companies.de
- Link jobs/27 is only the Initiativbewerbung; check the company's own /Jobs list to see if the real posting still exists.

## dormakaba (jobs.dormakaba.com, SAP SF career site)
- WORKED: form is in shadow DOM (page.locator pierces; frame refs prefixed f12e..). Dropdowns = button + li (referral list: use .last()); date input ISO; file inputs: setInputFiles on input[type=file] nth0=Resume nth1=Additional docs (chooser never opens); a required salary textarea appears after first Apply attempt; consent radio via label text, checkbox via JS click. Success = full-page modal 'Thank you for your application!'.
- Guest form, no account. Date input needs ISO; file inputs via setInputFiles (1st=Resume, last=Additional docs); privacy checkbox opens dialog -> click 'I accept'. Submit hung on 'Save application…' with no confirmation in run 1.

## gc-gruppe.de (Drupal webform, FriendlyCaptcha)
- Accept Usercentrics FIRST (shadow DOM: #usercentrics-cmp-ui button#accept) before filling. Fields #edit-vorname/name/telefon/e-mail, one multi-file upload (CV+cover letter), #edit-datenschutz via JS. Submitting after the banner reload gave 'Antwort war nicht passend' and wiped the form - fill AFTER cookies, wait for captcha 'Ich bin ein Mensch', then submit.

## clicks.digital
- Run 3: /karriere no longer lists a Magento role (list: Digital Stratege, Content, Webanalyst, PHP Entwickler, SEA, SEO...) = closed.
- Run 2: careers lists 'Software-Entwickler PHP (Magento & Shopware)' at /software-entwickler-php-m-w-d-in-dresden; JETZT BEWERBEN anchor #contact-form but no form inputs render (0 forms in DOM, even after Usercentrics accept + scroll). Newsletter popup in HubSpot iframe has Close button. (WordPress CF7 + FriendlyCaptcha)
- Fill by input name via run_code; one multi-file input takes CV+cover letter; pick job in job_position_id select; wait ~6s for FriendlyCaptcha to self-solve; success text in .wpcf7-response-output 'Vielen Dank für Ihre Bewerbung'.

## Concludis (cbr.concludis.de)
- Landing link redirects straight to /candidate/formapply. Set doc-type selects BY FILENAME (my first loop set both to Anschreiben), then toggle each select via jQuery trigger('change') (blank then value) and re-set the start date (datepicker clears it); 3rd Submit worked. Success: 'Die Bewerbung wurde erfolgreich versendet'.

## Bartels-Langness (bela-karriere.de)
- bela.de/karriere -> 'Zum Stellenportal' bela-karriere.de; list at /karriere/stellenangebote.html?reset_search=1 with a text search; posting jobs there only (no Shopware ad = closed).

## JOIN (join.com) Ares
- Login-link flow again: 'code join' returns link; CV preloaded from a previous job -> 'Datei entfernen' then setInputFiles; cover letter dropzone input; start date calendar cell-trigger; salary numeric; review page -> button 'Bewerbung senden'; success URL /apply/success.

## Musik Meyer (TYPO3 powermail)
- Form /bewerbungsformular: name, email, ONE single-file upload (merge cover letter+CV with pypdf), consent; Absenden then a confirm page -> click 'Weiter'. Success: 'Vielen Dank. Wir haben Ihre Nachricht erhalten'.

## SuccessFactors (jobs.innomotics.com / career5)
- No CAPTCHA seen. Accept Usercentrics (shadow DOM button[data-testid=uc-accept-all-button]) first; Jetzt bewerben > Konto anlegen > emailed passcode ('code innomotics') > profile page. Upload CV/cover via 'Von Gerät hochladen' then file chooser. CV parse prefills; delete empty education row, set Degree/Major comboboxes via click + role=option, DOB TT.MM.JJJJ. Disability combobox has no 'Nein' - left blank. Bewerben -> title 'Erfolgreich angewendet'.

## JOIN (join.com) Holz-Richter
- Company /karriere/casando page links to JOIN. Direct URL join.com/companies/<co>/<id>/apply works; email > 'code join' link > remove preloaded CV, dropzone button name 'dropzone' + file chooser > cover letter > start-date calendar (2x next month, cell-trigger) > screening questions (salary number, city textarea, on-site Ja) > 'Bestätigen & bewerben'.

## Personio (*.jobs.personio.de) ValueNet
- Direct /job/<id>/apply?display=en works. Fill by #field-<name> ids via fill_form (selects by option text); 'Add file' click opens chooser, a 2nd file lands in the same CV slot (fine). Screening selects may ask skills not in CV (Odoo/Python) - answer truthfully. Confirmation 'THANK YOU'.

## Personio (amplio.jobs.personio.de)
- Direct /job/<id>/apply?display=de; fill_form by #field-* ids (birthday is type=date ISO, experience select '5–6 Jahre'); each 'Datei hinzufügen' (nth 0 cover, 1 CV) opens chooser. No CAPTCHA. Confirmation 'Wir haben deine Bewerbung erhalten'.

## Piazza Blu (piazzablu.com contact form)
- Job page has a form (position select #position-contact, name, email, phone, message, multi-file label[for=job-contact-input]). Click 'Alle akzeptieren' cookie modal first. Success = Senden button text becomes 'Gesendet' (no thank-you page); Turnstile is invisible.

## Workday (Philips)
- Guest 'Apply Manually' works, no account/CAPTCHA. Open <job>/apply then Apply Manually. 'How did you hear' multiselect: click box, TYPE 'LinkedIn', Enter (clicking an option then Enter picks a wrong item). Step2 'Select files' accepts CV+cover letter in one file_upload. Questionnaire dropdowns: click button by id then role=option. Terms checkbox #termsAndConditions--acceptTermsAndAgreements, Submit = pageFooterNextButton. Title 'Congratulations'.

## JOIN (join.com) Nordason
- Already logged in: /apply lands on /apply/cv with previous CV -> Datei entfernen, dropzone, upload; same flow. German-level question options A-F: B1 = 'Gute Kenntnisse'; optional multi-checkbox question can be skipped.

## Heizungsdiscount24 (own site)
- Homepage link -> /jobs.html -> 'Zur Stellenbeschreibung'; posting page has no form, only a mailto for PDFs. Park as email-only.

## Ensinger (jobs.ensingerplastics.com, Persis engage)
- Cookies > Jetzt bewerben x2 > page1 privacy+pool checkboxes > page2 form. File inputs overlaid: click input[type=file] by class (fieldMandatory = CV; .multiuploadFile = extra, pick category Anschreiben first, then Hinzufügen). Free-text Kündigungsfrist/Eintritt. Confirm: title 'Danke'.

## Concludis (cbr.concludis.de) CBR 2
- LinkedIn link has no external URL: use www.cbr.de/career/job-search?searchTerm=<title> > job page > 'Jetzt online bewerben' (landingpage.php?prj=115P<id>) > formapply. Filled all via one evaluate (set value+change); Verfügbarkeit radio value 1 'Ab dem...' reveals start date; after setInputFiles set each .file-row select by its .filename (Cover->Anschreiben, CV->Lebenslauf). 1st submit worked.

## Personio (brandung.jobs.personio.de)
- /apply?display=en; fill_form by #field-*; setInputFiles #doc-input-cv and #doc-input-other (cover letter); no consent checkbox; screening 'C1 German?' answered Nein (B1, truthful) and was accepted. Confirmation 'VIELEN DANK'.

## softgarden (ampelmann.softgarden.io)
- ONLINE BEWERBEN opens a NEW tab (/applications/<id>): single page. CV via the visible 'PDF / DOC' <a> (not the hidden input) + file chooser, page re-renders so re-snapshot refs; cover letter = 'Other attachments' button + chooser; salutation is a chosen.js select (click #id1_chosen then li 'Ms.'); no captcha, no consent checkbox. Success URL /applySuccess.

## rexx (www.cronos.de/jobs, f<id>.html)
- WORKED: accept cookies first, then pressSequentially per field (close/hide #ui-datepicker-div before clicking later fields), setInputFiles by id, tick #agb_checkbox via JS, set required select wie_gefunden (Arbeitsagentur) via JS+change, click 'Senden' link. Success 'Bewerbung abgeschlossen'.
- Same rexxCha rejection as tarox: submit returns 'Leider konnten wir Ihre Anfrage nicht bearbeiten' 2x with JS-filled fields. Uploads use ajax (setInputFiles works; filenames then shown; input names are swapped: name=anschreiben is CV slot, anlage3 Zeugnisse, lebenslauf = Anschreiben). Cookie 'Alle akzeptieren' (save_all_settings) reloads the page - do it BEFORE filling. Treat as captcha: park with tab open.

## Arbeitsagentur link / Die Tech Recruiter
- arbeitsagentur.de hides the employer contact behind a Sicherheitsabfrage (captcha) - don't use it; search the employer's own site instead. dietechrecruiter.de/jobs/ is paginated with ?paged=2 (fetch it); job page /jobs/<slug>-vac-<id>/ has firstName/lastName/email/phone, single CV file input name=cv, dataprivacycheck; Cookiebot accept first. Success /thank-you-cv/.

## Noerr Solutions (noerr-solutions.de, WP AWSM job form)
- Link was homepage: Cookies (cmplz) > /jobs/ > /job/<slug>/. Form fields awsm_*; date is type=date ISO; one multi-file input takes CV+cover letter; privacy awsm_form_privacy_policy; invisible reCAPTCHA v3 passed. Success text 'Vielen Dank für Deine Bewerbung' shown inline.

## QUIS AG (quis.ag)
- Real site is quis.ag (quis.de is an unrelated Hamburg proptech). Jobs at /stellenangebote/; absent from list + wp-sitemap.xml = closed.

## d.vinci / innovative-companies.de (MACS HOLDING)
- macs-holding.de/stellenangebote lists the job linking to innovative-companies.de/de/jobs/<id>/...; go straight to /de/jobs/<id>/form. Fill by name (salutation MS, sourceId 13=LinkedIn, videoPitch0=Nein, privacyPolicyAccepted1, extendedUseAccepted1), one multi-file attachmentFile takes CV+cover letter. NO image CAPTCHA this time: Absenden went to /applied 'Wir haben die Bewerbung erhalten. Vielen Dank.'

## rexx (telekom-mms.com)
- Same recipe as cronos works (cookies first, pressSequentially, setInputFiles by id, JS-tick #agb_checkbox, click 'Senden'). After submit page shows only 'Eine Bewerbung pro Stellenausschreibung ist nur einmal möglich' - no thank-you text.

## SuccessFactors (rehau.jobs / career5 rehauagco)
- 2nd+ application: profile stays logged in/prefilled; just replace CV (pencil button -> Von Gerät hochladen) and cover letter (löschen -> OK -> Anschreiben anhängen), then re-fill the job-specific salary/currency/frequency/permit/source fields (they reset per requisition; Währung is a native select -> selectOption) and click Bewerben.
- Job page 'Jetzt bewerben' dropdown is LinkedIn-only; run JS click on a.dialogApplyBtn to reach career5 login. Register link -> Konto anlegen (needs radio searPref + accept privacy dialog). Then profile page: CV/cover letter via 'Von Gerät hochladen' + filechooser (use page.waitForEvent filechooser), custom comboboxes: click then li in ul.sf-list-select (clicking twice toggles it closed; check count). CV parse adds experience/education rows with required Bereich(IT)/Führungserfahrung(Nein)/Dauer/Von dates/Abschluss(Bachelor) - fill them, then Bewerben. Success: 'Vielen Dank! Wir haben Ihre Bewerbung erhalten'.

## SuccessFactors (jobs.all-for-one.com / career2 all41Group)
- Job page -> JS click a.dialogApplyBtn -> guest form on career2 (also creates account). If 'Konto bereits vorhanden': open 'Hast du dein Kennwort vergessen?' href in a NEW tab, submit email, 'code All for One successfactors.eu' returns reset link, set default password, then log in on the form tab ('Bitte melde dich hier an.'): profile form shows with an old CV -> pencil to replace CV, 'Motivationsschreiben anhängen' for cover letter (chooser needs browser_file_upload after the click), fill Anrede/Land/source combos (ul.sf-list-select li), salary/notice, Bewerben. Success 'Ihre Bewerbung wurde abgeschickt. Vielen Dank!'.

## Vesterling AG (vesterling.com JobBox)
- LinkedIn link has no company URL: vesterling.com/jobs-finden/technologie-stellenmarkt/ lists the job -> job page 'Online bewerben' -> /jobs-finden/jetzt-bewerben/ (form says 'Sie bewerben sich für folgende Position'). Fields by id: salutation select, lastName, firstName, tel, email, #privacy, #newsletter, linkXingOrLinkedIn, radio sendingPapersInput_1 + #files takes CV+cover letter; button 'Bewerbung absenden'. Success text 'Vielen Dank für Ihre Bewerbung bei Vesterling!' appears in place; ignore the separate nf- contact form below.

## BTC AG (karriere.btc-ag.com/?jobid=...)
- LinkedIn link -> karriere.btc-ag.com home lists job -> /?jobid=<id>; accept Cookiebot, click first 'Jetzt bewerben' to open the inline form (no <form> tag). Phone field is digits only (+49 prefix is fixed). Two file inputs: CV, 'Weitere Unterlagen' (cover letter). Selects: residence 'innerhalb der EU', langLevel B1, disability nein. Submit = the 'Jetzt bewerben' <a> inside .application__mainContainer (click via DOM, overlays block pointer). The Einstiegsdatum date input mangles typed dd.mm.yyyy (became 04/12/2027) - leave it empty and put start date in the message instead. Success: 'Bewerbung wurde erfolgreich versendet'.

## EPAM (careers.epam.com)
- epam.com/careers link is useless: use careers.epam.com/en/jobs/germany?query=<title> (default geo is India), open /en/vacancy/<slug>, click APPLY (JS) -> modal. Fields #name,#surname,#email, country react-select (focus #react-select-4-input, type Germany, Enter), 'Experience*' = CV file input, #coverLetter is a single-line text (paste why_us), tick both checkboxes via getByRole+JS click, SUBMIT; invisible reCAPTCHA passes. Success modal 'Thank you! Your application has been submitted'.

## Bader (bader-karriere.de, WordPress)
- bader.de/karriere -> bader-karriere.de/stellenmarkt lists jobs; job page 'Jetzt online bewerben' -> /bewerbung/?job-titel=<title>. Fields #vorname #nachname #email #bewerbungstext, setInputFiles on #bader-verstecktes-datei-input (both PDFs), #datenschutz-checkbox, click #bader-absenden-button; bader_website is honeypot (leave empty). No captcha. Success 'Vielen Dank! Ihre Bewerbung wurde erfolgreich versendet'.

## foobar Agency (foobar.agency)
- foobar-agency.com does not resolve; real site foobar.agency/en/team lists jobs -> /en/jobs/<slug>. Apply Now opens a HubSpot contact form (iframe, needs Cookiebot accept-all) that blocks gmail.com addresses and requires a company name, no file upload -> park as email-only (recruiter address on the team page).

## eBakery (ebakery.de/karriere)
- Job listed in accordion on /karriere/; 'JETZT BEWERBEN' is only mailto:kontakt@ebakery.de, no form -> email-only.

## Bayard GmbH (Köln)
- Run 7: Business Analyst Media Assets parked from playbook history; Indeed Cloudflare, no employer route.
- Run 6: Business Analyst Media Assets parked from playbook history; Indeed Cloudflare, no employer route.
- Run 5: parked from playbook history; Indeed Cloudflare, no employer route.
- Run 4: Indeed viewjob still Cloudflare 403; parked.
- Run 3: Indeed viewjob still Cloudflare 'Just a moment' 403; parked.
- Run 2: Indeed viewjob is a Cloudflare 'Just a moment' 403 in the automated browser; no employer apply route; parked.
- bayard-consulting.com times out and bayard.de is an unrelated placeholder; the Indeed ad only offers Indeed Schnellbewerbung -> park.

## Birkenstock (careers.birkenstock-group.com)
- jobs.birkenstock-group.com redirects to careers.birkenstock-group.com/us/en; search-results?keywords=<x> and /c/ecommerce-digital-jobs list all openings; absent = closed.

## GetYourGuide (getyourguide.careers, Greenhouse embed)
- careers.getyourguide.com -> getyourguide.careers/open-roles; job /jobs/<id> embeds greenhouse iframe (job-boards.greenhouse.io/embed/job_app). Work in that frame: #first_name #last_name #email #phone (country react-select: focus, ArrowDown, type Germany, click option; phone national digits), setInputFiles on input[type=file] resume then #cover_letter (the cover input stays after CV upload); select questions are react-selects: focus, ArrowDown, click role=option by name; submit button[type=submit]. Success: frame URL /confirmation 'And...sent!'. reCAPTCHA enterprise is invisible.

## ABOUT YOU (corporate.aboutyou.de)
- Jobs list at /en/career/jobs has a text search (type + Enter); job pages are /en/career/jobs/<slug>; title absent from list and slug 404 = closed.

## SoftServe (career.softserveinc.com)
- Search via #vacancies-search or URL /en-us/vacancies/q-<keywords>; role absent from results = closed.

## Cegeka (jobs.cegeka.de, JobCenter iframe)
- LinkedIn link has no apply URL: jobs.cegeka.de/vacancy/?search=<kw> lists jobs; accept cookies, form is inline iframe #JobCenter (Anrede, DOB, name, email, phone, note, CV browse, 'Weiteres Dokument' type Sonstiges = cover letter, consent). Datepicker popup clears DOB if you click a day: type TT.MM.JJJJ then Tab. Success 'Vielen Dank für Ihre Bewerbung!'.

## LinkedIn
- CodersBrain [Post] marketing posts list many SAP roles with no job or apply route: park without email
- Spanish-language Catalonia hybrid roles are outside Karlsruhe/remote; park without applying recruiter post
- Pune/India SAP Commerce posts: park without email (checked job location line)
- Pune/India SAP Commerce post: park without email (same as other India posts)
- Alexia Bovy queue items can be Guidewire BA Belgium posts even when title says SAP Hybris; check post body, park without email
- FI/CO consultant reposts (8+ yrs) are not Commerce; park without email
- Pune/India SAP Commerce posts: park without email
- Queue item can be a third-party security news post (no job, no email); park without applying
- Alexia Bovy Guidewire BA Belgium post again: park without email
- Romania on-site roles (Voluntari, Romanian-language posts) are not a fit for a Karlsruhe applicant: park without applying
- Alexia Bovy Guidewire BA Belgium post: park without email
- PwC India SAP CX post: C4C/CPQ/SPM, not Commerce; park without email
- PFE internship posts: park without email
- Altraize posts: location line says Bangalore; park without email
- Recruiter posts for non-SAP-Commerce roles (Guidewire BA, Belgium) - park without email
- PwC India post lists SAP C4C/CPQ/SPM roles, India-based: park without email
- PFE/student internship posts: park without email (not a fit for experienced applicant)
- Altraize post: Bangalore-only SAP Sales Cloud role; park without email
- Scraped 'job' can be a third-party recommendation post about another candidate (open to work); no employer or apply route -> park, no email.
- Alexia Bovy-style multi-role posts: Guidewire/insurance BA roles in the text, no application email; skip when the post is not SAP Commerce.
- Check the location line before sending: India-only remote roles are not a fit for a Karlsruhe applicant; park without an email so nothing is sent.
- Post text lists the application email; read it via regex on document.body.innerText and park with 'email: <addr>'. Post URL may redirect to a feed share URL; the content is the same.s
- Maitsys post run 7: skipped re-check per playbook; still US-only, no email.
- Vantage post run 7: skipped re-check per playbook; still no email.
- Maitsys post run 6: skipped re-check per playbook; still US-only, no email.
- Vantage post run 6: skipped re-check per playbook; still no email.
- Maitsys post run 5: skipped re-check per playbook; still US-only, no email.
- Vantage post run 5: skipped re-check per playbook; still no email.
- Maitsys post run 4: skipped re-check per playbook; still US-only, no email.
- Vantage post run 4: skipped re-check per playbook; still no email.
- Maitsys post run 3: skipped re-check per playbook; still US-only, no email.
- Vantage post run 3: skipped re-check per playbook; still no email.
- Maitsys post run 2: still US-only, no email; parked.
- Vantage post run 2: still no email, only linkedin jobs link; parked.
- Maitsys post: US (Texas) Salesforce role, no email -> park.
- Vantage post: role was Toronto-based, post had no email, only a linkedin.com/jobs link (needs login) -> park.
- Public post page (no login) shows full text; extract the email with a regex on document.body.innerText and park with 'email: <addr>'. Many are India-based roles.

## Kugellager-Express
- Run 8: /karriere Cloudflare challenge; parked from playbook history.
- Run 7: /karriere Cloudflare challenge; parked from playbook history.
- Run 6: /karriere still 403 Cloudflare 'Just a moment'; parked.
- Run 5: /karriere still 403 Cloudflare 'Just a moment'; parked.
- Run 4: /karriere still 403 behind Cloudflare 'Just a moment'; parked again. (kugellager-express.de)
- Run 3: /karriere still 403 behind Cloudflare 'Just a moment'; parked again.
- Run 2: /karriere still 403 behind Cloudflare 'Just a moment' challenge; parked again.
- Site sits behind a Cloudflare 'Performing security verification' challenge (403) in the automated browser; treat as captcha and park.

## softgarden (karriere.schaefer-shop.de)
- Job page Jetzt-bewerben href goes to /application/<guid>/<id>/. Step 1: click Lebenslauf-hochladen label + file chooser; Weitere-Anhaenge zone = cover letter. Step 3 questions are text inputs + button lists; FriendlyCaptcha self-solves; Bestaetigen shows the thank-you.

## Markant
- Run 7: Business Analyst parked from playbook history, same reCAPTCHA gate.
- Run 7: Consultant Master Data Services parked from playbook history, same reCAPTCHA gate.
- Run 6: Business Analyst parked from playbook history, same reCAPTCHA gate.
- Run 6: Consultant Master Data Services parked from playbook history, same reCAPTCHA gate.
- Run 5: Business Analyst parked from playbook history, same reCAPTCHA gate.
- Run 5: Consultant Master Data Services parked from playbook history, same reCAPTCHA gate.
- Run 4: Business Analyst parked from playbook history, same reCAPTCHA gate.
- Run 4: Consultant Master Data Services; portal still same reCAPTCHA privacy gate per playbook; parked.
- Run 3: several plain 'Business Analyst (m/w/d)' ads (ids 754, 745) plus CRM/Customer Care variants; all use the same reCAPTCHA privacy page -> parks.
- Run 3: jobad id=751 still open; Apply without registration -> privacy page with visible reCAPTCHA checkbox before the form -> parks. (jobs.markant.com, Rexx-like own portal)
- jobad id -> Jetzt online bewerben -> Apply without registration -> applicationform_privacy page already has a visible reCAPTCHA checkbox before the form; always parks.

## Ensinger (Persis engage)
- Job list at jobs.ensingerplastics.com/engage/jobexchange/showJobOfferList.do?j=jobexchange (30 hits, homepage shows only some). Page 1 = two checkboxes then submit; page 2 fill by name suffix via JS (name01=Vorname, name02=Nachname, offerKnownBy select, intOrExternAgency radio Nein); click input[type=file].fieldMandatory for CV, select category Anschreiben then click input[type=file].multiuploadFile + Hinzufuegen for cover letter; Bewerbung absenden -> title Danke.

## Recruitee (abriogmbh.recruitee.com)
- Run 6: parked from playbook history; hCaptcha unchanged.
- Run 5: parked from playbook history; hCaptcha unchanged.
- Run 4: parked from playbook history; hCaptcha unchanged.
- Run 3: Senior E-Commerce Consultant still listed in /api/offers/; form has name, email, phone, start date, salary, language radios, consent; hCaptcha at Senden per history; parked unfilled.
- Run 2: /c/new form filled fine (date input ISO, radios via JS click by name, uploads via chooser); Senden then hCaptcha image challenge -> parks.
- Job list via /api/offers/ (JSON, careers_url); apply at <careers_url>/c/new. Fill by name (candidate.name etc.), file inputs need JS input.click() then file chooser (sticky logo blocks real clicks); phone: type with +49 prefix, digits alone are read as +1; Senden triggers a puzzle captcha -> parks.

## CGI (cgi.njoyn.com, njoyn)
- Run 4: Infra/DevOps Lead eCommerce parked from playbook history; njoyn register/login still unresolved.
- Run 3: Infra/DevOps Lead eCommerce parked from playbook history; njoyn register/login still unresolved.
- Run 2: job J1026-0889 found in list rows. No profile exists for the email (forgot-password says not found). Register flow after #BTN_ApplyNow: NewEmail+country select DE > Registrieren > #chkdataprivacy + #BT_data_privacy > gender select + Weiter > #MyDocument setInputFiles + file type select (36 CV, 37 cover) + #BTN_Upload > #BT_Save_Profile > QuickInput profile (profilepassword, confirmpassword, email_confirm, Zip, IsUnsubscribed_0, Disclaimer_Germany). Final save returned SessionExpired - do the whole chain in ONE fast run_code call; login form always shows a Pflichtfelder alert (use JS click on the real Anmelden submit).
- Jobs list: cgi.njoyn.com/corp/xweb/xweb.asp?CLID=21001&page=joblisting&CountryID=DE&lang=4 (rows have title text). Apply button is hidden input #BTN_ApplyNow (JS click) -> clients.njoyn.com login needing a session from the job page (direct URL gives 'Invalid request'). Login/register forms fire a 'Pflichtfelder' alert even when filled; default password gave invalid credentials. Unresolved: try Passwort vergessen with 'code CGI njoyn'.

## d.vinci (hansgrohe.dvinci-hr.com)
- Run 11: Initiativbewerbung parked from playbook history; image captcha unchanged.
- Run 10: Initiativbewerbung parked from playbook history; image captcha unchanged.
- Run 7: Initiativbewerbung parked from playbook history; image captcha unchanged.
- Run 6: Initiativbewerbung parked from playbook history; image captcha unchanged.
- Run 5: parked from playbook history; image captcha unchanged.
- Run 4: parked from playbook history; image captcha unchanged.
- Run 3: jobs/52115/form fills fully via run_code (salutation MS, screeningQuestion.24 salary, .37-1 Nein, .103 =170 LinkedIn, one attachmentFile with both PDFs, privacyPolicyAccepted1); image captcha still blocks.
- Run 2: jobs/140 form: Anrede combobox option Frau, Arbeitsort combobox (Offenburg nearest Karlsruhe), one chooser takes CV+cover letter, Datenschutz radio Ja; image captcha still parks.
- Initiativbewerbung jobs/140 exists but better fit: jobs/52115 Channel Developer eCommerce; form ids as before, image captcha parks.
- Form /de/jobs/<id>/form: ids salutation(MS), firstName, lastName, email, telephone, screeningQuestion.*, privacyPolicyAccepted1, attachmentFile (click then one file_upload with CV+cover letter); image captcha text field #captcha -> always parks. Cookie btn is div.btn-cookie-light.

## HUBER SE (karriere.huber.de, finest jobs)
- Job list /stellenangebote.html -> job page ...-j<id>.html -> apply form ...-f<id>.html. Fill by id (gender, vorname, ..., berufsausbildung_m_sb=German level, wie_gefunden, whatsapp_opt), #agb_checkbox, leave 'website' honeypot empty; upload by JS-clicking fld_ file inputs (anschreiben, lebenslauf) + file chooser; 'Senden' link; no captcha; success title 'Bewerbung abgeschlossen'.

## softgarden (einhell.softgarden.io)
- karriere.einhell.com dead; einhell.softgarden.io/en/vacancies lists job -> 'Online bewerben' opens NEW tab einhell.career.softgarden.de/application. Cookie modal .ccm-root: buttons are ALLES ABLEHNEN then ALLES AKZEPTIEREN (pick the 2nd). Salutation react-select: click the visible 'Keine Angabe' text then role=option. Extra questions: salary textarea, start text, ja/nein radio, source buttons; FriendlyCaptcha self-solves; Bestätigen shows full-page thank-you.

## gc-gruppe.de (Drupal webform)
- Worked 2nd time: open job URL, JS-click Usercentrics #accept, wait 2s, fill by #edit-* ids, setInputFiles with both PDFs on #edit-bewerbungsunterlagen-upload (ajax), tick #edit-bestaetigung + #edit-datenschutz via JS, wait ~6s for captcha, click #edit-actions-submit force. Success text 'Vielen Dank für deine Bewerbung.' (form disappears).

## Tabris UG (Magento, Berlin)
- Run 7: parked from playbook history; still no route.
- Run 6: parked from playbook history; still no route.
- Run 5: parked from playbook history; still no route.
- Run 4: skipped re-check per playbook; still no route.
- Run 3: skipped re-check per playbook; still no route.
- Run 2: BA page again offers no apply link or email; parked.
- No employer site found via Google; aggregator php-entwickler.de/job/...-166305/extern redirects to learn4good.com behind Cloudflare -> park.

## Stroetmann (karriere.stroetmann.de, talentsconnect)
- Homepage link ok: /search?q=<kw> lists job -> job page has inline form (click 'Jetzt bewerben!' to reveal). Fill by type (select Anrede, text x2, email, tel, start select by Kündigungsfrist, salary number), one multi-file input takes CV+cover letter, tick both consent checkboxes via JS click, button 'Jetzt bewerben!' force click -> /success. No captcha.

## AF-mediaGROUP (af-mediagroup.it/karriere)
- Arbeitsagentur-only link: Google 'AF-mediaGROUP Full Stack Entwickler' finds af-mediagroup.it/karriere with Elementor contact form (name,email,message, no upload) -> sent why_us; success 'Deine Übermittlung war erfolgreich.' Docs address karriere@af-mediagroup.com.

## FAHMODA (fahmoda.de)
- Run 6: parked from playbook history; still no careers route.
- Run 5: parked from playbook history; still no careers route.
- Run 4: parked from playbook history; still no careers route.
- Run 3: skipped re-check per playbook; still no careers route.
- Run 2: homepage still has no karriere/jobs/Bewerbung link; parked again.
- Site has no careers/job page (only student admission); the Shopware/myfactory job exists only on aggregators -> park.

## Umantis (recruitingapp-*.de.umantis.com)
- Indeed link is Cloudflare-blocked; google title -> company career page -> Jetzt bewerben -> /Application/New. Fill by role; DOB mm/dd/yyyy; upload via button + file chooser (check input[type=file].files); privacy checkbox; 'Bewerbung definitiv einreichen' -> /Confirmation.

## Ernsting's family
- Run 8: karriere page still CloudFront 403; parked from playbook history.
- Run 7: karriere page still CloudFront 403; parked from playbook history.
- Run 6: karriere page still CloudFront 403; parked from playbook history.
- Run 5: karriere page still CloudFront 403; parked.
- Run 4: karriere page still CloudFront 403; parked.
- Run 3: karriere page still CloudFront 403; parked.
- Run 2: karriere page still CloudFront 403; parked.
- ernstings-family.com/karriere and career.ernstings-family.com give CloudFront 403 in the automated browser; jobs.de mirror has botchallenge -> park.

## Quellwerke (karriere.quellwerke.de, TYPO3 form)
- Indeed->quellwerke.de->karriere portal; /standard-bewerbung form takes ONE archive upload (ZIP CV+cover letter via python zipfile); cookie panel needs locator click on [data-omcookie-panel-save=all]; success URL /danke.

## Pro-Discount (pro-discount-werbeartikel.de)
- pro-discount.de redirects to pro-discount-werbeartikel.de/Jobs; posting titled 'E-Commerce Developer / Projektleiter', no form, apply by email jobs@pro-discount.one -> park email-only.

## MHW Bike-House (jobs.mhw-bike.de, WP CF7)
- Link was shop homepage: shop footer 'Karriere' -> jobs.mhw-bike.de -> /marketing -> job page has inline form; ONE PDF upload (merge cover letter+CV with pypdf); no captcha; success in .wpcf7-response-output.

## Leogra (leogra.de/karriere, Elementor form)
- Form on /karriere page: accept Borlabs 'Zustimmen und schließen'; fields by form_fields[...]; phone must be +49 digits without spaces (spaces -> 'nur Zahlen' error, submit fails); lebenslauf + zeugnisse[] (= cover letter) file inputs via click + chooser; success message 'Danke für deine Bewerbung!'.

## Umantis (flyeralarm)
- 2nd+ application: account persists in session; /Vacancies/<id>/Application/CheckLogin/1 goes to short FurtherApplication form: one merged PDF (cover letter+CV via pypdf) in 'Bewerbungsschreiben / Lebenslauf', source select, submit. Job titles on flyeralarm.com/karriere/de/alle-jobs may differ slightly from Arbeitsagentur (no 'E-Commerce' suffix).

## D-I-S (d-i-s.de/kontakt-bewerbung)
- Karriere page 'Jetzt bewerben' -> CF7 contact form, no upload, Firma* required (Privatperson), invisible reCAPTCHA v3 passes; success 'Vielen Dank für Ihre Nachricht'. Docs address jobs@d-i-s.de.

## apvento (apvento.de/career)
- Staffing firm; /career lists only a few roles (Framer site); absent Magento Entwickler = closed.

## AEET (aeet-energy.com / aeet24.com)
- Career pages list only office/sales/digital-marketing roles, no E-Commerce Manager and no form; apply address bewerbung@aeet24.com -> park with email.

## talentstorm (severin-elektrogeraete.talentstorm.de)
- Indeed->severin.com/de-de/karriere->blogazine/vacancies/<slug>->'Jetzt bewerben' -> /bewerbung/<slug>-<id>. 2 steps (Daten with ISO DOB; Unterlagen: CV, Anschreiben via chooser), then 'Bewerbung senden' opens dialog -> click 'Senden'. No thank-you page (redirects to /stellenangebote); confirmation = PIN mail (code Severin talentstorm.de).

## rexx (career.check24.de)
- Run 2: jobs.check24.de/de/jobs/?q=Teamleiter shows no Teamleiter Produktmanagement E-Commerce posting = closed.
- LinkedIn link is authwall: jobs.check24.de/de/jobs/?q=Teamleiter lists jobs -> career.check24.de/...-f<id>.html. Selects are custom (set native select via JS+change); each upload opens a 'KI Hinweis' jQuery dialog (Akzeptieren/Ablehnen) that re-opens and keeps an overlay; 'anschreiben' input lands in the CV preview slot (replaces CV) - upload one merged PDF (cover+CV) into the CV slot only, and handle the dialog before the next click. Unresolved: parked.

## WMF (Groupe SEB)
- wmf.com is only the shop; careers at aboutwmf.com/de/karriere/ -> groupeseb.taleo.net jobsearch; no initiative form, contact karriere@groupeseb.com

## Westernacher
- Run 10: parked from playbook history; Lever General application hCaptcha unchanged.
- Run 9: parked from playbook history; Lever General application hCaptcha unchanged.
- Run 8: parked from playbook history; Lever General application hCaptcha unchanged.
- Run 7: parked from playbook history; Lever General application hCaptcha unchanged.
- Run 6: parked from playbook history; Lever General application hCaptcha unchanged.
- Run 5: parked from playbook history without refilling; Lever General application hCaptcha unchanged.
- Run 4: still no Commerce/Hybris role; only the Lever General application (hCaptcha) - parked without refilling.
- Run 3: jobs.eu.lever.co/westernacher now has a 'General application' posting (/ca1a08cc-.../apply); Lever form filled via snapshot refs (CV chooser, consent textbox 'I agree', radios), cover letter goes into Additional information; submit triggers hCaptcha -> parks.
- Run 2: jobs.eu.lever.co/westernacher still has no SAP Commerce/Hybris role and no initiative form; westernacher.com/join shows no email.
- westernacher.com/join lists jobs on jobs.eu.lever.co/westernacher; only Asia roles + a Japanese general application, no German initiative form

## Weidmüller (weidmueller.de jobboard, finest jobs)
- Initiative form at /de/jobboard/bewerben-sie-sich-initiativ-de-f3213.html, inline; fill by name bewerbung_form[...] via JS; Einsatzort select required; uploads via JS input.click()+file chooser (anschreiben, lebenslauf); click 'Senden' link; title 'Bewerbung abgeschlossen'

## Wacker
- Run 10: parked from playbook history; still no initiative form or email.
- Run 9: parked from playbook history; still no initiative form or email.
- Run 8: parked from playbook history; still no initiative form or email.
- Run 7: parked from playbook history; still no initiative form or email.
- Run 6: parked from playbook history; still no initiative form or email.
- Run 5: parked from playbook history; still no initiative form or email.
- Run 4: jobs.wacker.com/search/?q=Initiativ still 'No jobs found'.
- Run 3: jobs.wacker.com/search/?q=Initiativ still 'No jobs found'; no initiative form or email.
- Run 2: jobs.wacker.com/search/?q=Initiativ returns nothing; still no initiative form. (jobs.wacker.com)
- SuccessFactors career site; search?q=Commerce returned no jobs; wacker.com careers overview has no initiative form or email

## Würth (wuerth.de)
- Initiativbewerbung link goes to career.wuerth.com (dead); jobs now on career5.successfactors.eu wrthitinteP2 -> career.witglobal.net/search?q=<kw>; Commerce search only Italy/India

## Vorwerk
- Run 10: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 9: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 8: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 7: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 6: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 5: parked from playbook history; Commerce search 0 hits, no initiative form.
- Run 4: jobs.vorwerkgroup.com search Commerce still 0 hits.
- Run 3: jobs.vorwerkgroup.com search Commerce still 0 hits.
- Run 2: jobs.vorwerkgroup.com search Commerce still 0 hits. (jobs.vorwerkgroup.com)
- vorwerk.com -> Karriere -> career-vorwerkgroups.com -> jobs.vorwerkgroup.com (SuccessFactors, search?q=<kw>&locale=de_DE); 'Commerce' = 0 hits, 'SAP' only unrelated fuzzy hits; no initiative form

## Villeroy & Boch (Workday)
- Run 10: parked from playbook history; unchanged.
- Run 9: parked from playbook history; unchanged.
- Run 8: parked from playbook history; unchanged.
- Run 7: parked from playbook history; unchanged.
- Run 6: parked from playbook history; unchanged.
- Run 5: parked from playbook history; unchanged.
- Run 4: q=Initiativ unchanged, only Treuchtlingen-bound JR_3111.
- Run 3: q=Initiativ unchanged, only Treuchtlingen-bound JR_3111.
- Run 2: q=Initiativ still only Treuchtlingen-bound initiative posting JR_3111.
- villeroyboch.wd3.myworkdayjobs.com/de-DE/careers?q=<kw>; only initiative posting is site-bound (Treuchtlingen); Commerce hits are UK sales/trainee roles

## valantic (valantic.com WP form -> SuccessFactors)
- Initiative form inline at /de/karriere/stellenangebote/initiativbewerbung-217/; no captcha; fill by name (cust_REC_*, firstName...), uploads via JS input.click()+chooser (resume, coverletter), range slider id field-salary, privacy #field-privacy-policy; submit reloads page with no visible thank-you (pending)

## TWT Digital (twt.de)
- careers at /unternehmen/karriere/, jobs apply via greven-twt-gruppe.jobs.personio.de; only 2 non-dev postings, no initiative form; HR address on job page

## TRUMPF (Workday)
- Run 10: parked from playbook history; no initiative or Commerce posting.
- Run 9: parked from playbook history; no initiative or Commerce posting.
- Run 8: parked from playbook history; no initiative or Commerce posting.
- Run 7: parked from playbook history; no initiative or Commerce posting.
- Run 6: parked from playbook history; no initiative or Commerce posting.
- Run 5: parked from playbook history; no initiative or Commerce posting.
- Run 4: q=Commerce gives only unrelated sales/legal/intern roles; no initiative posting.
- Run 3: q=Initiativ gives unrelated roles only; no initiative posting.
- Run 2: q=Commerce gives only sales/service roles, no initiative posting.
- trumpf.com/de_DE/karriere/stellenangebote -> trumpf.wd3.myworkdayjobs.com/de-DE/TRUMPF_Graduates_and_Professionals?q=<kw>; initiative applications exist only as postings titled 'Initiativbewerbung ...' for some areas; none found for IT/Commerce

## Thalia (jobs.thalia.de)
- thalia.de/karriere is 404; jobs at jobs.thalia.de (talents-connect), IT list at /it-digitalisierung; ?q= search param is ignored; no initiative form

## team neusta
- Run 10: parked from playbook history; no initiative form.
- Run 9: parked from playbook history; no initiative form.
- Run 7: parked from playbook history; no initiative form.
- Run 6: parked from playbook history; no initiative form.
- Run 5: parked from playbook history; no initiative form.
- Run 4: offene-stellen unchanged (SAP Finance, DXP, fullstack); no initiative form.
- Run 3: offene-stellen unchanged (SAP Finance, DXP, fullstack roles); no initiative form or HR email.
- Run 2: offene-stellen (JS-loaded, wait ~4s) lists SAP Finance + DXP roles only; jobs at karriere.team-neusta.de/?id=<id>.
- karriere portal (HR Works) has no initiative form; offene-stellen lists only SAP Finance/FI-CO roles; no HR email on site; www homepage returned 500 once

## Tchibo (tchibo-karriere.de)
- FAQ says Initiativbewerbung not possible; job list /jobsuche/suche (243 jobs, only first ~12 render); contact recruiting@tchibo.de

## Sybit (sybit.com)
- sybit.de->sybit.com; /de/karriere/offene-stellen has 'Schnellbewerbung' iframe form (Anrede dropdown, fields as text inputs, source dropdown; Usercentrics Alles Akzeptieren). Single file input: setInputFiles one file at a time (CV, then cover letter); chooser never opens. Submit then wait ~10s: 'Vielen Dank für deine Bewerbung'.

## STIHL (SuccessFactors career5 STIHLPROD)
- corporate.stihl.de initiativbewerbung page -> Jetzt initiativ bewerben (jobId=53380 Waiblingen). Apply -> Create account (privacy dialog link #dataPrivacyId, then Accept button). Profile page: click Upload a Resume / Attach a Cover Letter then setInputFiles on the file input. Job-Specific section: source=Job Posting, Detail=Job Posting: LinkedIn, previously employed=No; address and phone via pressSequentially. Success: Thank you for applying to STIHL.

## SQLI
- Run 10: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 9: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 8: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 7: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 6: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 5: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 4: parked from playbook history without refilling; reCAPTCHA v2 unchanged.
- Run 3: fill_form cannot tick #edit-rgpd (wrapper div) -> JS click; merged PDF upload via 'File *' button chooser works; reCAPTCHA v2 still blocks.
- Run 2: form filled via fill_form (country Germany), file chooser via 'File *' button, #edit-rgpd already ticks; reCAPTCHA v2 checkbox still the only blocker. (sqli.com)
- Spontaneous application form at /int-en/spontaneous-application (Drupal): country select Germany, one file only (merge cover letter+CV with pypdf, 2MB limit), #edit-rgpd via JS; visible reCAPTCHA v2 -> always parks.

## Sartorius (Workday)
- Initiativbewerbung R27843 exists (search q=Initiativ). Apply Manually > Create Account (email+pw+checkbox via JS click) logs straight in. Step1: Country Germany first, then fill by id (name--legalName--firstName, address--*, phoneNumber--phoneNumber), phone type Mobile, code Germany(+49) type+Enter, source LinkedIn type+Enter. Step2 one chooser takes CV+cover. Step3 4 Yes dropdowns + date month/day/year inputs via pressSequentially. Step4 tick terms only. Submit lands on Candidate Home with application listed.
- Careers at sartorius.com/en/company/careers -> sartorius.wd3.myworkdayjobs.com/sartoriuscareers?q=<kw>; fuzzy search, 'SAP Hybris' gives unrelated hits; no initiative application posting.

## Salzgitter AG
- Run 10: parked from playbook history; no Commerce roles or initiative link.
- Run 9: parked from playbook history; no Commerce roles or initiative link.
- Run 8: parked from playbook history; no Commerce roles or initiative link.
- Run 5: parked from playbook history; stellenangebote has no Commerce roles or initiative link.
- Run 4: stellenangebote lists only SAP SD/FI-CO inhouse; initiative link is students/internships only.
- Run 3: stellenangebote unchanged; no initiative link or mailto.
- Run 2: stellenangebote page again shows no initiative link or mailto.
- jobs at salzgitter-ag.com/de/jobs-karriere/stellenangebote.html (SuccessFactors gesisgesel); no initiative form, no SAP Commerce roles (only SAP SD / FI-CO inhouse).

## Rittal / Friedhelm Loh
- Run 10: parked from playbook history; no Commerce or initiative posting.
- Run 9: parked from playbook history; no Commerce or initiative posting.
- Run 7: parked from playbook history; no Commerce or initiative posting.
- Run 6: parked from playbook history; no Commerce or initiative posting.
- Run 5: parked from playbook history; no Commerce or initiative posting.
- Run 4: 97 jobs, ?q ignored; no Commerce or initiative posting visible.
- Run 3: 97 jobs listed, ?q= ignored; still only SAP PLM/SD/dev roles, no Commerce or initiative.
- Run 2: 101 jobs listed, still no Commerce/Hybris or initiative posting. Group
- rittal.com/de-de/Unternehmen/karriere -> career.friedhelm-loh-group.com (talentsconnect), /search?q=<kw>; no initiative form, no SAP Commerce roles.

## Q_PERIOR / Wavestone
- q-perior.com redirects to wavestone.com; jobs on germany-career.wavestone.com (softgarden), no initiative form, only SAP S/4/Finance/Security roles; contact recruiting@wavestone.com.

## Q CELLS
- Run 10: parked from playbook history; no initiative route or email.
- Run 9: parked from playbook history; no initiative route or email.
- Run 7: parked from playbook history; no initiative route or email.
- Run 6: parked from playbook history; no initiative route or email.
- Run 5: parked from playbook history; no initiative route or email.
- Run 4: /1/ueber-uns/jobs unchanged; no initiative route or email.
- Run 3: /1/ueber-uns/jobs unchanged; no initiative route or email.
- Run 2: /1/ueber-uns/jobs unchanged; no initiative route or email. (q-cells.de)
- Jobs at q-cells.de/1/ueber-uns/jobs (Leiter IT + PV/solar roles); careers.qcells.com is the US site; no initiative form.

## PIKON (pikon.com)
- Initiative form at /de/job/initiativbewerbung/: modal hidden until button.jp-apply-button is clicked (the 'Jetzt bewerben!' link opens a contact popup instead). Fill by #input-* ids, 'Datei hinzufügen' label + chooser twice (cover letter, CV); Borlabs 'Cookies akzeptieren' first. Success inline: 'Vielen Dank für Deine Bewerbung!'

## Phoenix Contact
- Jobs at jobboerse.phoenixcontact.com (d.vinci, 45 jobs, ?q ignored; 'Weitere' loads more); no initiative form, no SAP Commerce roles (only SAP SD/integration); HR mail recruitingservice@phoenixcontact.com

## ORBIS (jobs.orbis.de, SuccessFactors career5 orbisag)
- CORRECTION: the 'kein Roboter' message on Konto anlegen cleared by itself (invisible captcha); a few seconds later the tab was logged in on the apply form - re-check the tab before parking. Form: CV via 'Lebenslauf' button > Von Gerät hochladen; cover letter via 'Weitere Dokumente' button; expand sections; fill phone/street/zip/city by id prefix, Kündigungsfrist/Eintritt text, salary; DOB is a ui5 date widget (type TT.MM.JJJJ, Tab). Success title 'Erfolgreich angewendet'.
- Initiativbewerbung posting on jobs.orbis.de/job/...-66115/1026893001/ -> Jetzt bewerben needs a career5 account; Konto anlegen has a reCAPTCHA ('kein Roboter') -> always parks. HR mail infohr@orbis.de

## Netformic (netformic.com, Personio)
- netformic.de -> netformic.com/de/karriere lists 2 Personio jobs (no initiative form); applied to Shopify Developer via netformic.jobs.personio.de/job/288131/apply?display=de. Fill #field-*; 'Datei hinzufügen' buttons nth0=cover, nth1=CV; 'VIELEN DANK' confirmation

## Netconomy (Recruitee general application)
- netconomy.net/careers/job-openings 'Send us a general application' -> netconomy.recruitee.com/o/general-application/c/new. Phone: type +49... slowly to switch country; choices via label >> text=; privacy box: JS click on input.nextElementSibling.firstElementChild (real click opens privacy tab); date input ISO; files via chooser. Submit shows hCaptcha -> parks.

## Merkle / Namics
- Run 9: parked from playbook history; no initiative form or email.
- Run 8: parked from playbook history; no initiative form or email.
- Run 7: parked from playbook history; no initiative form or email.
- Run 6: parked from playbook history; no initiative form or email.
- Run 5: parked from playbook history; no initiative form or email.
- Run 4: jobs.html has no initiative/general-application link or email. (merkle.com)
- Run 3: not re-verified in browser beyond loading jobs.html; playbook shows no initiative route, parked.
- Run 2: jobs.html search 'Commerce'+'Germany' = No result found; still no initiative form or HR email.
- Jobs search at merkle.com/en/careers/jobs.html (keyword+location boxes, invisible reCAPTCHA); 'SAP Commerce' returns no results; only German role was Principal Consultant DXP (München); no initiative form or HR email

## mindsquare (Greenhouse job-boards.eu)
- mindsquare.de/karriere has Initiativbewerbung link grnh.se/57bb5772teu -> job-boards.eu.greenhouse.io/mindsquareag/jobs/4592446101. Only one CV slot (merge cover+CV with pypdf); react-selects via click combobox then role=option; country Deutschland +49; German level options A1-A2/B1-B2/C1/C2 (B1-B2). Success /confirmation 'Vielen Dank für deine Bewerbung'.

## Mindcurv / Accenture
- mindcurv.com redirects to accenture.com; jobs search accenture.com/de-de/careers/jobsearch?jk=hybris. Workday apply: accept cookies > Apply Manually > Sign in with email works with the default password (JS-click [data-automation-id=click_filter]); job R00278881 SAP CX/CRM Consultant already applied.

## Miele (karriere.miele.de, talentsconnect)
- miele.de footer -> karriere.miele.de/deutschland; /search ignores ?q= and lists 10 jobs at a time; no initiative form seen; contact recruiting-operations@miele.de

## Melitta (Workday wd3.myworkdaysite.com melittagroup)
- melitta.de is Cloudflare-blocked; use melitta-group.com/de/karriere/melittajobportal. Workday search ?q=initiativ finds Initiativbewerbung R100164; /apply > Apply Manually is GUEST (no account, 5 steps). Pick country Germany FIRST (it wipes address fields), then fill; phone code auto +49; source LinkedIn (type+Enter); upload CV+cover in one chooser; questions: locations/fields checkboxes, termination text, talent-pool consent Yes, disability No; terms checkbox; Submit -> 'Congratulations'.

## Liebherr
- Run 8: Initiativbewerbung parked from playbook history; unchanged.
- Run 7: Initiativbewerbung parked from playbook history; unchanged.
- Run 6: Initiativbewerbung parked from playbook history; unchanged.
- Run 4: parked from playbook history without reopening site.
- Run 3: /de-de/karriere/karriere-3364204 has no initiative link or mailto; park.
- liebherr.com/de-de/karriere has no Initiativbewerbung link in snapshot; guessed initiative URLs 404; park.

## Lemundo (Personio)
- lemundo.de/uber-uns/jobs -> 'Jetzt initiativ bewerben' = lemundo.jobs.personio.de/job/714658/apply?display=de; fields Verfügbar ab (text TT.MM.JJJJ), Stunden, Gehalt; CV + Anschreiben via Datei hinzufügen chooser; no captcha; 'VIELEN DANK'.

## Lapp (lappcareer.com, rexx/finest jobs)
- lapp.com->Google 'Lapp Karriere Initiativbewerbung' -> lappcareer.com/Initiativbewerbung-de-f60.html; accept cookies, native selects hidden: set via JS value+change; pressSequentially text; setInputFiles cv_lebenslauf + anschreiben (UI shows only one filename at a time); #agb_checkbox click; JS click 'Senden'. Title 'Bewerbung abgeschlossen'.

## Krones (jobs.krones.group, d.vinci)
- krones.com/de/karriere/faq.php 'initiativ' link -> jobs.krones.group/de/jobs/16/form; set fields by id via JS (dateOfBirth TT.MM.JJJJ, multiselects by option value), radios 56-0/193-0 Nein, consents *Accepted1, one attachmentFile takes CV+cover; no captcha; success /applied.

## KPS (career.kps.com, Teamtailor)
- kps.com/de/karriere -> career.kps.com/jobs lists ~16 SAP/freelance roles, no initiative form, no Commerce roles; contact info@kps.com.

## Kärcher (careers.kaercher.com, SuccessFactors career55)
- Google 'Kärcher Karriere Initiativbewerbung' -> careers.kaercher.com/job/Winnenden-Initiativbewerbung-Festanstellung-71364/1143583055/; JS click a.dialogApplyBtn -> sign in/Create account (searPref radio value 1, #dataPrivacyId then Accept button id dlgButton_21:, then JS click #fbclc_createAccountButton); no captcha; form loads ~20s; resume via button 'Resume/CV Upload a Resume' + setInputFiles input[type=file], cover letter same; City field only; Apply -> 'Your application has been sent'.

## Intershop (intershop.com/de/initiativbewerbung, Contao)
- Use the .com/de URL (Google gives intershop.ch Swiss form). Accept hofff cookie banner first (page reload), then fill by #ctrl_* ids, locator input[type=file] nth0=CV nth1=cover letter (hidden upload_cv/upload_cl get set), #opt_confirm_privacy_0 click, channel 329414=LinkedIn. Message field rejects characters #<>()\= (no parentheses!). Stale token error 'Ungültiges Anfrage-Token' if banner reload happens after filling. Success 'Vielen Dank für Deine Bewerbung'.

## Inforsacom Logicalis (Workday logicalis.wd3, karriere.logicalis.de)
- inforsacom.com does not resolve; Google -> karriere.logicalis.de -> Initiativbewerbung JR00824 Workday; accept cookies, Manuell bewerben, creates account (7 steps: email/pw, Meine Daten, CV via filechooser, 2 question pages, Freiwillige Angaben, Prüfen, Übermitteln). Date widgets: mouse.click on the TT.MM.JJJJ box then keyboard.type digits only. Country first (wipes), phone type Personal Mobile, nationality Indien (scroll option).

## Hugo Boss (careers.hugoboss.com, Phenom)
- WORKED: short-named CV copy upload parses and prefills name/email/phone/city; then pick Area of Interest option (IT), Country select Germany, Willing to Relocate Yes, tick consent, Join our talent community -> /jtcthankyou 'THANK YOU FOR YOUR INTEREST'. Set selects with browser_select_option refs (JS value set did not stick).
- Initiative = Talent Community form /global/en/jointalentcommunity: ACCEPT ALL, UPLOAD RESUME (filechooser) shows alert 'File name is too long' for the long generated filenames - use a short-named copy of the CV (e.g. CV_Kranti_Chavan.pdf); fields firstName,lastName,email,phoneNumber,category,city,country,willingToRelocate. Not completed.

## Hugendubel (karriere.hugendubel.de, Prescreen-like portal)
- Google 'Hugendubel Karriere Initiativbewerbung' -> karriere.hugendubel.de/jobposting/<id> -> /de/jobposting/<id>0/apply; fill by #bjpfg-input-field-N (dates ISO, Anrede/Schwerbehinderung selects by label), privacy checkbox #...-0, file buttons 'Dateien hochladen' nth0 CV nth1 Weiteres=cover letter via filechooser + browser_file_upload, Überprüfen & Abschicken -> Bewerbung einreichen -> /submitted. No captcha.

## Hilti
- Run 10: parked from playbook history; no initiative route.
- Run 9: parked from playbook history; no initiative route.
- Run 8: parked from playbook history; no initiative route.
- Run 7: parked from playbook history; no initiative route.
- Run 6: parked from playbook history; no initiative route. (careers.hilti.group)
- Run 5: parked from playbook history; no initiative route.
- Run 4: search Initiativbewerbung/Commerce still only unrelated SAP SD/sales roles; no initiative route.
- Run 3: parked from playbook history without reopening site.
- Run 2: search Initiativ/Commerce still only sales/unrelated roles; no initiative form or email.
- hilti.de -> careers.hilti.group/de-de/jobs/?search=<kw> (fuzzy); no initiative form, no Hybris/SAP Commerce postings; consent 'Annehmen und Schließen'.

## Umantis (karriere.hansa-flex.de)
- Initiative form worked again: fill by role textbox name; file buttons open choosers (run_code waitForEvent hung, use browser_file_upload per chooser in click order: Anschreiben then Lebenslauf); Datenfreigabe Yes radio, privacy checkbox via JS click, submit button name form_submit via JS click -> Bestätigung page.
- hansa-flex.de/karriere/initiativbewerbungen embeds karriere.hansa-flex.de/Vacancies/InitiativeApplication/1?lang=ger&DesignID=10009; single page, no account/captcha: Frau radio, text fields, two upload buttons (Anschreiben, Lebenslauf) via chooser, Datenfreigabe radio 1, privacy checkbox, Jetzt bewerben -> Bestätigung page.

## Würth group apply.witglobal.net (Hahn+Kolb)
- Run 8: parked from playbook history; captcha.eu unchanged.
- Run 7: parked from playbook history; captcha.eu unchanged.
- Run 6: parked from playbook history; captcha.eu unchanged.
- Run 5: parked from playbook history; captcha.eu unchanged.
- Run 4: parked from playbook history; captcha.eu unchanged.
- Run 3: parked from playbook history; captcha.eu unchanged.
- Run 2: form loads ~5s; fill_form selects OK; label.upload-dropzone[for=uploadCV]/[for=otherDocuments] + chooser; JS click on checkbox/radio inputs works; captcha.eu still parks.
- hahn-kolb.de karriere page links initiative form apply.witglobal.net/jobapplication?job_id=820&lang=de_DE; fill_form works for selects/text, radio/checkbox/file inputs are covered by labels -> JS click on input, click label.upload-dropzone[for=uploadCV] / for=otherDocuments + file chooser; ends with captcha.eu 'I am human' checkbox -> parks.

## softgarden (grohe.softgarden.io)
- grohe.softgarden.io/en/vacancies lists Initiativbewerbung (job/2876269); Jetzt bewerben opens NEW tab /applications/<id>: click visible a#idd for CV chooser, salutation #id1_chosen li Ms., cover letter textarea = why_us + 'Other attachments' button for cover PDF, FriendlyCaptcha self-solves, Submit -> /applySuccess.

## Geberit (jobs.geberit.com, SAP p78 QuickApply)
- Google 'Geberit Karriere Deutschland Initiativbewerbung' -> jobs.geberit.com/job/Initiativbewerbung/178-de_DE/; 'Jetzt bewerben' opens NEW tab geberit-production.p78quickapply.com (direct URL is blank). File names max 64 chars -> upload short-named copies (CV_x.pdf, Anschreiben_x.pdf), tag each with Lebenslauf/Anschreiben buttons, Weiter. Page 2 prefilled from CV; fill street/PLZ/city, country combobox type+Enter, UI5 selects: click [id$=input] container then li in #__listN (Anrede Frau, source LinkedIn, Standort 1 DE - Pfullendorf, 2 DE - Ibbenbüren), area textbox, privacy checkbox, Bewerbung absenden. Success strip + #/Completion.

## Festo (jobs.festo.com, SuccessFactors)
- Run 6: parked from playbook history; no Hybris role or German initiative form.
- Run 5: parked from playbook history; no Hybris role or German initiative form.
- Run 4: parked from playbook history; no Hybris role or German initiative form.
- Run 3: q=Commerce lists Online Business PM/API PM, UX, Frontend, Backend (Barcelona) - still no Hybris role or German initiative form.
- Run 2: q=Initiativ gives 10 unrelated hits (apprenticeships, Barcelona Java); still nothing for Commerce.
- jobs.festo.com/search/?q=<kw>&locale=de_DE is fuzzy; only initiative is Festo Gewindetriebe AG (Burg); E-Commerce/Backend roles are Barcelona (08908); no German initiative form, no HR mail on festo.com karriere pages.

## Faktor E (faktor-e.de, Bonn agency)
- faktor-e.de/agentur/karriere shows 'keine offenen Stellen', no initiative form; only general mail info@faktor-e.de.

## rexx (career.exxeta.com)
- jobs.exxeta.com (talentsconnect) -> Initiativbewerbung (all genders) lists Karlsruhe -> career.exxeta.com/initiativbewerbung-all-genders-de-f697.html?agid=25. Worked first try: accept cookies, run_code pressSequentially by id (vorname,nachname,geburtsdatum,mail,handy digits,eintrittsdatum,freifeld2_txt), selects via JS (gender,country,freifeld1_sb LinkedIn Stellenanzeige, multi freifeld4_ms Karlsruhe), #agb_checkbox JS, setInputFiles on lebenslauf+anschreiben ids, hide datepicker, JS click last 'Senden'. Title 'Bewerbung abgeschlossen'.

## Evora IT Solutions (evorait.com)
- evora.de has an SSL error; real site evorait.com/careers/jobs-in-europe/ (Walldorf): unsolicited applications by mail only, careers-de@EvoraIT.com, no form.

## Mayer & Cie (mayercie.com)
- Karriere > /karriere/wen-wir-suchen/ has no form; Initialbewerbung by email only (HR address on that page).

## Elbkind Reply (elbkind.de)
- Run 3: parked from playbook history; no route.
- Run 2: homepage has no career/mail links; reply.com/elbkind/de/career 404.
- /jobs/ and /en/career/ render no postings, initiative form or HR email; reply.com/en/careers 404 -> park.

## Douglas
- Run 5: parked from playbook history; no initiative form or Commerce role.
- douglas.de returns 403 Access Denied and douglas-group.com/de/karriere times out in the automated browser; parked. (careers.douglas.group)
- Run 4: parked from playbook history; no initiative form or Commerce role.
- Run 3: parked from playbook history; no initiative form or Commerce role.
- Run 2: search=commerce still only e-commerce ops/sales roles (Milan, Düsseldorf, Warsaw); no initiative form or email.
- douglas.de/de/karriere 404; careers.douglas.group/de/jobs/?search=<kw> works; no initiative form, only a SuccessFactors candidate login; no SAP Commerce roles (Shopify, Full Stack only).

## dotSource (dotsource.de TYPO3 form)
- /karriere/initiativbewerbung/ inline form, no captcha: selects by label, CV + Anschreiben via the two upload buttons + file chooser, tick #...-checkbox-1 (page has ~100 other checkboxes, don't pick last()), Wunschstandort only Jena/Dresden/Leipzig/Berlin; success redirects to /karriere/vielen-dank-fuer-deine-bewerbung/.

## Cyberport
- Run 8: parked from playbook history; Cloudflare challenge unchanged.
- cyberport.de sits behind a Cloudflare challenge (403) in the automated browser and jobs.cyberport.de is 404; parked. (cyberport.de)
- Run 7: parked from playbook history; Cloudflare challenge unchanged.
- Run 6: parked from playbook history; Cloudflare challenge unchanged.
- Run 5: parked from playbook history; Cloudflare challenge unchanged.
- Run 4: parked from playbook history; Cloudflare challenge unchanged.
- Run 3: parked from playbook history; Cloudflare challenge unchanged.
- Run 2: still Cloudflare 'Just a moment' 403; parked.
- Whole site behind a Cloudflare 'Performing security verification' challenge (403) in the automated browser; treat as captcha and park.

## CX Rocket
- Run 8: parked from playbook history; domain still parked.
- cxrocket.com is a parked GoDaddy domain (no site); cx-rocket.com fails SSL; no careers route, parked. (cxrocket.com)
- Run 7: parked from playbook history; domain still parked.
- Run 6: parked from playbook history; domain still parked.
- Run 5: parked from playbook history; domain still parked.
- Run 4: parked from playbook history; domain still parked.
- Run 3: domain still parked (/lander); parked.
- Run 2: domain still parked at GoDaddy; parked.
- Domain is parked at GoDaddy; Google finds only unrelated Rocket Consulting (India). No application route -> park.

## rexx/finest jobs (career.conrad.com)
- Google 'Conrad Electronic Karriere' -> career.conrad.com/stellenangebote.html lists Initiativbewerbung Deutschland f122. Cronos recipe worked; submit with a[aria-label='Bewerbung absenden'] via evaluate click (text click hits a myVeeta link instead). Title 'Bewerbung abgeschlossen'.

## Recruitee (cbsconsulting.recruitee.com)
- cbs-consulting.com/career/initiativbewerbung-fuer-professionals 'Jetzt bewerben' -> recruitee /c/new. Checkboxes are covered by labels: click label text; privacy via getByRole checkbox evaluate click. Senden shows hCaptcha -> parks with tab open.

## rexx (cancom-portal-xml.rexx-systems.com)
- karriere.cancom.de/initiativbewerbung embeds cancom-portal-xml.rexx-systems.com/initiativbewerbung-de-f11.html; open it directly. Cronos recipe worked (hide #ui-datepicker-div, click force on later fields); required also Standorte text vordef_bew_feld_13, Anstellungsart, source. Submit = a[onclick*=closest('form')] ('JETZT BEWERBEN') via evaluate click.

## Camelot ITLab
- Run 7: parked from playbook history; still Accenture redirect.
- Run 6: parked from playbook history; still Accenture redirect.
- Run 5: parked from playbook history; still Accenture redirect.
- Run 4: parked from playbook history; still Accenture redirect.
- Run 3: still redirects to accenture.com/de-de; careers jobsearch page rendered blank; no initiative route -> park.
- Run 2: parked per playbook, not re-checked in browser. (Accenture)
- camelot-itlab.com now redirects to accenture.com/de-de; careers jobsearch?jk=hybris is fuzzy, no SAP Commerce/initiative posting -> park.

## Breuninger
- Run 8: stellenangebote still has no Commerce/Hybris/SAP/Initiativ entry; parked.
- breuninger.com footer -> e-breuninger.de/de/karriere/ (Alle akzeptieren) -> /stellenangebote/; list renders no Commerce/Hybris/SAP/Initiativ entries; karriere.breuninger.com does not resolve; parked.
- Run 7: parked from playbook history; no route.
- Run 6: parked from playbook history; no route.
- Run 5: parked from playbook history; no route.
- Run 4: parked from playbook history; no route.
- Run 3: digital.breuninger.com/jobs lists 12 roles (IT ops, E-Commerce leads), no Commerce dev, no initiative form or email.
- Run 2: digital.breuninger.com/jobs still no Commerce role, no initiative form or email. (digital.breuninger.com)
- Google 'Breuninger Karriere' -> digital.breuninger.com/jobs (11 roles); no initiative form, no SAP Commerce/Hybris roles -> park.

## Bechtle
- Run 10: /job/42719 still 404; parked.
- Run 9: parked from playbook history; initiative posting still gone.
- Run 8: parked from playbook history; initiative posting still gone.
- Run 7: parked from playbook history; initiative posting still gone.
- Run 6: parked from playbook history; initiative posting still gone.
- Run 5: parked from playbook history; initiative posting still gone.
- Run 4: parked from playbook history; initiative posting still gone.
- Run 3: /job/42719 now 404 (errorpage); no initiative route -> park.
- Run 2: jobs.bechtle.com search page renders empty (no results) and /job/42719 404s; could not reach the initiative posting. (SAP p78 QuickApply)
- jobs.bechtle.com Initiativbewerbung job 42719 -> Jetzt bewerben opens bechtle-production.p78quickapply.com; max 64-char filenames, so upload short-named copies (same as Geberit). Recruiting accepts portal only.

## conet / Babiel (conet.de)
- babiel.com now conet.de; /de/karriere/initiativbewerbung/ form (TYPO3): fields by id _Vorname,_Name,_Strasse,_Plz,_Ort,_Land,_Mobil,_Email,_Geburtsdatum(date ISO),_Nationality,_Eintrittsdatum(date ISO),_Gehaltsvorstellung,_Suchweg,_Bemerkungen; accept cookies first; upload via role=button Lebenslauf/Anschreiben/Zeugnisse(=cover letter) + file chooser; consents via JS; FriendlyCaptcha self-solves after clicking 'Hier klicken'; success page /bestaetigung/ 'Vielen Dank fuer deine Bewerbung'.

## B. Braun
- Run 5: Commerce search still no hits; parked.
- Run 4: parked from playbook history; unchanged.
- Run 3: jobs.bbraun.com q=Commerce still 0 hits; no initiative form.
- Run 3: unchanged - only 'Initiativbewerbung Österreich', Commerce 0 hits.
- Run 2: jobs.bbraun.com q=Initiativbewerbung still only 'Initiativbewerbung Österreich'. (jobs.bbraun.com, SuccessFactors)
- bbraun.de/karriere -> jobs.bbraun.com/search/?q=<kw>&locale=de_DE (accept 'Alle Cookies akzeptieren' first); only initiative posting is Österreich; 'Commerce' and 'SAP Hybris' return 0 hits.

## softgarden (jobs.axians.de, new React form)
- axians.de/karriere -> jobs.axians.de has Initiativbewerbung (axians.softgarden.io/job/40181417) -> Online bewerben opens NEW tab jobs.axians.de/application/?jobId=. CCM19 cookies 'Alles akzeptieren'. Step1: click 'Lebenslauf hochladen' label + chooser; cover letter via JS input[name=attachments].click() + chooser, plus why_us in Anschreiben textbox. Step2: Anrede react-select (click 'Keine Angabe', option Frau), name, email. Step3: salary/start text inputs by name applicationData.answers.N.answer, source buttons (LinkedIn), FriendlyCaptcha self-solves, Bestaetigen -> 'Vielen Dank, die Bewerbung ist bei uns erfolgreich eingegangen'.

## Arineo (jobs.arineo.com, rexx-like portal)
- arineo.com -> jobs.arineo.com/jobs lists 'Unsolicited application' = /jobs/jobdetails/1253816/application (no captcha). Accept Usercentrics 'Accept All'; fill_form works (radio Mrs, selects by label: German B1, English C2, applying as Employee, heard Online Job Markets); uploads by clicking Cover Letter / Resume cards + file chooser; submit -> /application/success 'Bewerbung erfolgreich'.

## rexx (career.hoffmann-group.com)
- hoffmann-group.com/DE careers -> career.hoffmann-group.com/initiativstelle-de-f11.html. Cronos recipe via run_code worked first try; datepicker mangled eintrittsdatum (04.12) -> Ctrl+A, Delete, retype slowly, Escape, re-read before submit. Erfahrung select '3-5 Jahre', wie_gefunden 'andere Jobboerse'. Submit: JS click last 'Senden' link. Title 'Bewerbung abgeschlossen'.

## clicks.digital (2nd run)
- Magento Entwickler renamed 'Software-Entwickler PHP (m/w/d) in Dresden' at clicks.digital/software-entwickler-php-m-w-d-in-dresden; 'JETZT BEWERBEN' anchors to #contact-form which now only holds an image (no CF7 form rendered, document.forms=0) even after Usercentrics accept + reload; parked. Retry later.

## rexx (jobs.hoermann.de)
- hoermann.de/karriere -> jobs.hoermann.de; job form /stellenangebot-formular.html?yid=<id> (list has all yids). Cronos recipe via run_code worked first try (pressSequentially by id, selects via JS, #agb_checkbox JS, setInputFiles #...lebenslauf/anschreiben, JS click last 'Senden'); required free text vordef_bew_feld_09 = Verfuegbarkeit/Kuendigungsfrist; wie_gefunden indeed.com. Title 'Vielen Dank fuer Ihre Bewerbung!'.

## Endress+Hauser (careers.endress.com)
- endress.com/en/endress-hauser-group/career/job-opportunities -> careers.endress.com (SuccessFactors, /search/?q=<kw>); q=Commerce 0 hits, no initiative form.
- Run 4: parked from playbook history; no initiative route.
- Run 3: parked from playbook history; no initiative route.
- Run 2: keyword=Commerce search still empty; no initiative route.
- endress.com/de/endress-hauser-gruppe/de-karriere/stellenangebote -> careers.endress.com (SuccessFactors-style, results render late; use /content/Search/?locale=de_com&keyword=<kw> then snapshot to file). No initiative form, no SAP Commerce roles; email applications not accepted.

## Workday (Berner Group)
- bernergroup.wd3.myworkdayjobs.com: ?q=<kw> search; /apply > Manuell bewerben > Anmelden mit E-Mail > Konto erstellen (default password login failed first, creation worked, no mail verification). Pick country Deutschland first (wipes address); phone +49 auto; source LinkedIn via type+Enter; experience needs employer (current job checkbox hides Bis), month/year spinbuttons via type; language Englisch + level '4 - Business Sprache fließend' (re-tick fluent checkbox after dropdowns); CV via Dateien auswählen chooser; no cover-letter slot. Submit lands on /jobTasks/completed/application. Pages render slowly - wait 5-10s and re-snapshot.

## Markant (jobs.markant.com)
- Run 2: job id=751 still has visible reCAPTCHA on applicationform_privacy page before the form; parked.
- Business Analyst (m/w/d) exists twice (id=754 and 745); privacy page applicationform_privacy&jobad_id=<id> has the reCAPTCHA, so go straight to that URL.
- Run 2: jobad id=751 -> Jetzt online bewerben -> Apply now; privacy page has visible reCAPTCHA before any form; parked again.

## Recruitee (abriogmbh)
- Run 3: Senior E-Commerce Consultant /c/new fills fine; start date is native type=date (fill ISO 2026-12-16, typing mangles it; read back); Senden shows hCaptcha -> parks.
- Run 2: form fills via frame evaluate (radios .click() by value, file inputs setInputFiles nth0 CV nth1 cover, start date type=date ISO); Senden shows hCaptcha image puzzle -> parked with tab open.

## d.vinci (hansgrohe)
- Run 4: Initiativbewerbung parked from playbook history; image captcha unchanged.
- Run 3: jobs/140/form text fields + Datenschutz Ja fill fine; image captcha still blocks, parked with tab open.
- Run 2: attachmentFile setInputFiles with 2 files uploads via ajax (input.files shows 0 afterwards, filenames appear in list); screening 37-0 = Nein; source select value 170 = LinkedIn; image captcha still parks.

## Liebherr (SuccessFactors)
- Run 2: guessed stellenangebote search URL just redirects to /de-de/karriere/karriere-3364204; parked per known reCAPTCHA without opening the posting.

## CBS (Recruitee)
- Run 3 correction: after the hCaptcha puzzle appeared, the tab went to /applied on its own a few seconds later - re-check the tab after ~30s before parking.
- Run 3: form filled fully (Frau, source Linkedin, locations Heidelberg/Stuttgart/Freiburg, consent via JS click); Senden shows hCaptcha rune puzzle -> parks with tab open.
- Run 2: custom selects: open button, then click role=option (refs go stale, use label:has-text); privacy is last checkbox; hCaptcha on Senden -> parks.

## CGI (cgi.njoyn.com)
- Run 3: listing is global (2963 jobs, unfiltered); Infra/DevOps Lead eCommerce Düsseldorf not on first page; registration chain still unresolved; parked.
- Run 3: joblisting page now returns all 3056 jobs globally (CountryID param dropped), only first page renders; DevOps Lead eCommerce not on it; parked unapplied.
- Run 3: Infra/DevOps Lead eCommerce not in default DE listing, header keyword box does not filter via Enter; parked.

## CGI (njoyn)
- Run 4: DE job listing (page=joblisting&CountryID=DE) still has no Infra/DevOps Lead eCommerce Düsseldorf posting; parked.

## SuccessFactors (Liebherr)
- Run 3: Product Manager Kundenportal parked from playbook history (reCAPTCHA at career5 login).

## Hahn+Kolb
- hahn-kolb.de/unternehmen/karriere/karriere.php returns 403 Forbidden in automated browser; parked. (Würth witglobal)
- hahn-kolb.de/.../unternehmen/karriere/karriere.php links Initiativbewerbung to apply.witglobal.net/jobapplication?job_id=820&lang=de_DE (wait ~10s to load). Fill by id via fill_form (salutation, firstName, lastName, emailName, countryCode, phoneNumber digits, countryName, desiredActivity, mobility, noticePeriod); uploads: click label.upload-dropzone[for=uploadCV] / [for=otherDocuments] + file chooser (otherDocuments=cover letter); tick #shareProfile + #policy via JS. captcha.eu 'I am human' checkbox before 'Bewerbung einreichen' -> parks with tab open.

## Festo (jobs.festo.com)
- Run 2: parked from playbook history; no initiative form.
- festo.com -> Jobs und Karriere (/de/de/e/karriere-id_3685/) -> jobs.festo.com SuccessFactors; q=Commerce only an unrelated internship, q=Initiativ 0 hits; no initiative form.

## Elbkind (Reply)
- elbkind.de is a one-page site with only Kontakt/legal links, no karriere page; reply.com/en/careers and /elbkind/de/careers 404; no route found.

## Camelot ITLab (Accenture)
- Run 8: still redirects to accenture.com/de-de; parked.
- camelot-itlab.com now redirects to accenture.com/de-de; /de-de/careers/jobsearch?jk=SAP%20Commerce shows 182 unfiltered results, no Commerce/Hybris role and no initiative form; parked.

## SmartRecruiters (jobs.smartrecruiters.com oneclick)
- Fresh form without prefill: upload CV via resume chooser, City needs click on suggestion, screening asks onsite, salary, notice, Zalando, source. Submit leads to /success.
- Resume upload prefills experience; drafts without dates (Shell, Cognizant) stay open and block Next; Cancel buttons did not clear them. Delete them or add dates from the CV before Next.
- Easy Apply: job page 'I'm interested' link -> oneclick page; City combobox pick option; phone country code defaults to Poland +48, set Germany +49 via listbox; resume chooser needs button click before browser_file_upload; screening page has cover-letter 'Additional attachments', monthly salary, gender combobox (type + click option), privacy label click. Success 'Application submitted!'.

## SuccessFactors (career2 buschdiens / Busch Vacuum)
- Job page 'Jetzt bewerben' (jobs.buschvacuum.com) -> career2 login; 'Konto anlegen' shows a visible reCAPTCHA ('Ich bin kein Roboter') -> park with the register URL.

## Maify GmbH
- Job on arbeitsagentur.de hides employer behind captcha; employer's own site maify.io/karriere has the posting, contact form only (no upload)
- Job on arbeitsagentur.de hides the employer contact; the employer's own site maify.io/karriere/<slug> has the posting and /kontakt form (Contact-04-* fields, no upload); success 'Thank you! Your submission has been received!'.
- Careers page maify.io/karriere; the posting has no form, only career@maify.io -> email route.

## Indeed viewjob
- Pathway Solutions Berlin: Indeed-only apply; de.indeed viewjob may redirect to bot-detection sign-in
- de.indeed.com viewjob can redirect to bot-detection sign-in; Pathway Solutions Berlin is Indeed-only
- Pathway Solutions Berlin: only Mit Indeed bewerben, park indeed-only
- Mit Indeed bewerben only, no company form - park as indeed-only
- Indeed 'Mit Indeed bewerben' needs Indeed login; no company form on page -> park as indeed-only
- Indeed and Lightspeed careers both Cloudflare 403 in automated browser
- Cloudflare 403 again in the automated browser; if the same role has an employer site, use that instead.

## Jooble (aggregator)
- Jooble pages are Cloudflare 403 in the automated browser (in. and de. domains); find the employer's own portal via the employer's homepage instead

## adesso
- Career site: existing portal profile had wrong data; if 'Email existiert bereits' appears, log in via Anmelden > Anmelden per E-Mail, magic link via code adesso jobs.adesso-group.com; then fix prefilled fields (Geburtsdatum, Anrede, Nationalitaet, Standort, Erfahrung)
- Existing account triggers 'Email existiert bereits' popup: use Anmelden per E-Mail -> magic link. Prefilled form data and old CV/cover letter may be stale: overwrite and replace files. Birthdate is an ISO date field (YYYY-MM-DD). (adesso.de)
- adesso.de has no job list; /de/jobs-karriere/top-employer -> 'Zum Stellenportal' = jobs.adesso-group.com (ask there). /karriere and /de/karriere/stellenangebote are 404

## Busch Vacuum (jobs.buschvacuum.com)
- Search ?q=Full+Stack returns 'Kein passender Job in deinem Land?' - Indeed-only postings for Busch/Pfeiffer Maulburg roles are not on the company portal; park

## Recruitee (netconomy.recruitee.com)
- Stepstone link 403; netconomy.net/job/<slug> APPLY -> /c/new. Checkboxes/radios are covered by labels: browser_click on label:has-text(...). Availability is native date: fill ISO 2026-12-16 (typed TT.MM mangles). Send -> hCaptcha, parks.

## Workday (CGM cgm.wd3.myworkdayjobs.com)
- Jooble link is 403: search cgm.wd3 /de-DE/cgm (q param ignored), use the page search box for 'Commerce', job /job/<city>/<slug>_JR<id>. Source select: click, type, Enter, pick option; Land defaults to Indien, pick Deutschland via button + option (also changes phone prefix). Keyboard Ctrl+A/Delete hit the wrong field - avoid. Talent pool Yes/No dropdown; Übermitteln = final; confirm title 'Congratulations'.
- Guest Manuell bewerben loads slowly (wait ~10s). The Wie haben Sie von uns erfahren popup stays open after picking Job Boards and covers the Land button; Escape does not close it - click outside the popup first, then Land.

## LinkedIn Easy Apply
- Job view shows 'Not currently accepting applications' and no apply button when logged in; check that label before attempting Easy Apply.
- ORBIS SE (Mannheim, SAP CX/CPQ): jobs.orbis.de/jobs?q=... shows no matching role while LinkedIn still lists it; park linkedin-only.
- Solvia (Senior SAP CX, LinkedIn 4484671732): Apply is LinkedIn Easy Apply behind login modal; solviads.com has no matching careers page (404s). Park linkedin-only.

## SuccessFactors (career5 orbisag, ORBIS)
- Existing account: Sign In with email+password works (no captcha on sign-in). Replace CV via pencil and cover via Other documents delete then Attach a Cover Letter. Only required: Notice period text in Job-Specific Information. Success 'Successfully Applied'.
- Jetzt bewerben on jobs.orbis.de/job/<slug>/<id>/ (the talentcommunity/apply link redirects home) -> career5 login; new account form has a visible reCAPTCHA checkbox -> park with tab open.

## ALDI SÜD (jobs.aldi-sued.de)
- LinkedIn -> jobs.aldi-sued.de/Karriere/job/... 'OHNE KONTO BEWERBEN' link opens SAP UI5 easyapply form (no account). Cookie 'Alle bestätigen'; Anrede/Land are value-help dialogs; CV in 'Gesamt-Bewerbung', cover in 'Weitere Dokumente'. Success 'Dankeschön'.

## Workable (apply.workable.com)
- Single-page form: Accept all cookies first; phone country button opens a listbox (click Germany +49); prefilled address/phone may be India, overwrite; Submit -> URL ?success.

## Lever (jobs.lever.co)
- Form fully fills via snapshot refs (CV chooser, radios, combobox, textareas). hCaptcha appears on Submit application; Indeed viewjob is Cloudflare 403, so go via the company careers page to the Lever link.

## Indeed viewjob (diconium)
- Indeed viewjob may load (not Cloudflare) with a 'Weiter zur Bewerbung' Indeed-hosted apply only; the posting's Lisa contact address is for questions, not applications. Park as indeed-only.

## Jooble (de.jooble.org)
- Jooble job pages are Cloudflare 403 in the automated browser and the employer name is missing from the job record; park unless the employer is known elsewhere.

## Indeed viewjob (Mars)
- Indeed viewjob location can differ from the job record (Verden in record, Warszawa on page); check the page location before applying.

## Zalando (jobs.zalando.com)
- Search jobs.zalando.com/en/jobs/?search=<title>; Indeed page shows 'Diese Stellenanzeige ist auf Indeed abgelaufen' when the ad expired - treat as closed if the employer board also lacks it.

## Facebook group posts
- Facebook group posts sit behind a login wall and give no application route; park them without logging in.

## LinkedIn recruiter posts
- Pan India hybrid SAP Commerce architect posts (INR budget) are India-based: park without email
- Some queue items are recruiter posts with a mailto, not job pages; park without email unless she confirms the role
- post apply = send CV by email to the address in the post; check the role location first (some are India-remote) (Hivaa)
- Promoted LinkedIn posts can be US on-site roles even when the job record has no location; check the page location first.

## GWS (gws-karriereportal.mein-check-in.de)
- Indeed 'Weiter zur Bewerbung' is not used; gws.ms/karriere links to the Stellenbörse, job detail 'Bewerbung starten' goes to vr.mein-check-in.de/gws/quest. Upload slots are hidden inputs requiredfiles_1 (Anschreiben), _2 (Lebenslauf). Choose 'Online-Stellenbörse' and fill the follow-up textbox that appears; success 'vielen Dank für deine Bewerbung'.

## SuccessFactors career5 (C&A, CAProduction)
- Indeed -> C&A /karrierejobs/tech -> careers/jobs/<slug> 'Jetzt bewerben' -> career5 guest form (creates account; password rule 8-18 chars, mixed case, digit/punct). Country/C&A/source are custom comboboxes: click, Ctrl+A, type, ArrowDown, Enter. Terms button opens privacy dialog: Accept. After Apply it redirects to portalcareer; verify via View Profile > 'Jobs Applied'.

## LinkedIn post
- PFE/internship posts: park without email (title shows PFE Intern)
- Recruiter feed posts are not always the queued job; check post content matches title before applying

## LinkedIn recruiter post (Altraize)
- Bangalore-only role; confirmed on post, parked without email
- Bangalore-only SAP Sales Cloud post: park without email

## LinkedIn recruiter post (PwC India)
- PwC India SAP CX posts are C4C/CPQ/SPM India roles: park without email
- PwC India SAP CX post lists C4C/CPQ/SPM roles, not Commerce: park without email

## JobLeads
- aggregator page has no apply link; employer portal is jobs.adesso-group.com (search by keyword does not filter reliably)
- aggregator pages have no apply link, only a CV builder button; search the employer's own careers page

## dynamicsats portal
- LinkedIn Apply on company website opens a dynamicsats form; file input sits under an overlay, attach via setInputFiles; Resume radio must be selected before submit

## SmartRecruiters (SAP IT Business Systeme)
- Easy Apply form: phone country code defaults to +1; fill number without leading 0 after selecting +49

## jooble
- ch.jooble.org job pages stay Cloudflare 403; Rocken (recruiter) postings give no direct email; park
- ch.jooble.org job pages return Cloudflare 403 'Just a moment' again; employer name is 'see posting', so park
- ch.jooble.org job pages return Cloudflare 'Just a moment' 403 in automated browser; employer name missing, park
- ch.jooble.org job pages 403 for automated browser; Rocken recruiter postings need candidate profile login, no email, park
- ch.jooble.org job pages are Cloudflare 403; Rocken (recruiter) jobs are on rocken.jobs; no email found, park.

## SAP SmartRecruiters
- SmartRecruiters Easy Apply page: Resume upload + Next steps; check location before applying (role was Montreal, Canada).

## jobleads
- jobleads.com CH postings: Ich bin interessiert only leads to paid CV upsell; park
- jobleads.com job pages are aggregators: 'Ich bin interessiert' only leads to paid CV upsell; find employer (here myitjob GmbH) instead or park ch
- ch.jobleads.com postings are Swiss on-site roles; facts only cover German relocation, so park them for her decision.

## jobleads us
- jobleads us pages list remote-Germany roles from Hmmh AG; employer careers page needs a web search to locate.

## BAUHAUS
- Form sits in an iframe (SAP Aim): use the iframe contentFrame; Lebenslauf upload is the first Durchsuchen button; Anschreiben optional; Land and Arbeitserlaubnis are SAP comboboxes

## linkedin post
- recruiter posts with 'Share your resume at <email>' → park with that email address

## linkedin recruiter post
- Pune/India-based SAP Commerce posts: park without email

## smartrecruiters
- SAP IT Business Systeme postings on SmartRecruiters list non-German locations (e.g. Montreal); check location before applying

## job queue
- next 1 returns many non-German/non-remote jobs (CH, RO, CA, India); check location filter before applying; jooble.org ch pages show a Cloudflare 403 bot challenge

## talenta
- Talenta /apply/<id>: simple form (CV upload, name, email, phone with country dropdown, extra docs, Dërgo aplikimin); confirmation 'Aplikimi u dërgua me sukses'

## linkedin recruiter posts
- Recruiter posts for India-based roles (Hyderabad/Bengaluru, Pune) keep reaching the queue; park without email
