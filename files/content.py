greeting = """
Liebe Teilnehmerin, lieber Teilnehmer, <br>
vielen Dank, dass Sie an unserer Online-Studie teilnehmen möchten.
<br><br>
Im Laufe dieser Studie wird Ihnen eine kurze Beschreibung einer Unternehmenssituation sowie Profile von Führungspersonen 
in Textform dargestellt. 
Bitte lesen Sie sich die Texte sorgfältig durch und beantworten Sie die zugehörigen Fragen. Die Bearbeitungszeit der
 Studie beträgt etwa <b>15 Minuten</b>.
<br><br>
Bevor das Online-Experiment beginnt, lesen Sie bitte die auf der nächsten Seite folgenden allgemeinen Informationen zu 
Experimenten unserer Abteilung sowie die spezifischen Informationen zu dieser Online-Studie. Diese Informationen werden 
standardmäßig vor jedem Experiment allen Teilnehmer:innen gegeben. <br><br>
Auf der daran anschließenden Seite werden wir Sie dann nach Ihrer Prolific ID fragen.<br><br>
"""
screening_page_content = dict(
    title="Screening",
    statustext="Klicken Sie auf 'Weiter', um mit dem Experiment zu beginnen",
    screening_info=(
        "Eine mehrmalige Teilnahme an dieser Studie ist leider nicht möglich. "
        "Um auszuschließen, dass Sie bereits im Vorfeld an dieser oder einer sehr ähnlichen Studie teilgenommen haben, "
        "benötigen wir Ihre E-Mail-Adresse. "
    ),
    email_instruction="Bitte geben Sie Ihre E-Mail-Adresse ein",
    email_pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$",
    email_match_hint="Bitte geben Sie eine gültige E-Mail-Adresse ein.",
    data_protection_info=(
        "Ihre E-Mail-Adresse wird getrennt von Ihrem Experimentaldatensatz und in einer Form, die "
        "keine Rückschlüsse auf Ihre tatsächliche E-Mail-Adresse ermöglicht, gespeichert. "
        "Sie wird ausschließlich für den Abgleich mit E-Mail-Adressen von "
        "vorherigen Teilnehmenden erhoben."
    ),
    exclusion_title="Sie sind ausgeschlossen worden!",
    exclusion_icon="times-circle",
    exclusion_message="Leider können Sie an diesem Experiment nicht teilnehmen.",
)

informed_consent_content = dict(
    experimenter_in_charge="Johannes Rollwage",
    experimenter_in_charge_email="rollwage@psych.uni-goettingen.de",
    privacy_officer="Herr Prof. Dr. Wiebe",
    privacy_officer_email="datenschutzvorfall@uni-goettingen.de",
    study_email="j.boeser@mailbox.org",
    consent_accept_label="Akzeptieren",
    consent_reject_label="Ablehnen",
    # language=HTML
    title="Einverständniserklärung",
    statustext="",
    # language=HTML
    introduction="""<span style="font-size: large; "><b>Allgemeine Informationen 
    zum Datenschutz</b></span>""",
    # language=HTML
    experiment_info="""Bei der Durchführung von Experimenten werden durch die dabei zu 
    treffenden Entscheidungen der Teilnehmer:innen Daten generiert. Diese Daten werden 
    wissenschaftlich durch die Abteilung für Wirtschafts- und Sozialpsychologie des 
    Georg-Elias-Müller-Institutes für Psychologie ausgewertet. Dabei werden alle Forschungsdaten 
    grundsätzlich getrennt von personenbezogenen Daten gespeichert, die eine direkte 
    Identifizierung einzelner Teilnehmer:innen erlauben würden.""",
    # language=HTML
    anonymity_info="""<b>Eine nachträgliche Verknüpfung von Forschungsdaten mit Merkmalen, 
    die einen direkten Rückschluss auf Ihre Person zulassen, ist im vorliegenden Versuch 
    nicht möglich!</b>""",
    # language=HTML
    personal_data_info="""Auf der folgenden Seite werden wir Ihre Prolific ID abfragen, um Ihre Teilnahme zu 
    dokumentieren. """,
    # language=HTML
    data_disclaimer="""Die anonymen Forschungsdaten werden für die Erstellung von 
    wissenschaftlichen Forschungsarbeiten und Vorträgen genutzt. Diese Arbeiten werden 
    veröffentlicht. In den Veröffentlichungen ist die Zuordnung von Forschungsdaten zu einzelnen 
    Personen ausgeschlossen. Anonymisierte Daten können ebenfalls im Sinne einer transparenten und 
    offenen Wissenschaft Dritten zur Verfügung gestellt werden. Personenbezogene Daten werden 
    grundsätzlich nicht an Dritte weitergegeben.""",
    # language=HTML
    consent="""<span style="font-size: large; "><b>Einwilligungserklärung zur Datenerhebung und Datenverarbeitung</b></span>
    <br><br>
    Ich erkläre mich damit einverstanden, dass im Rahmen dieser Studie mich betreffende 
    personenbezogene Daten/Angaben durch die Versuchsleitung erhoben und verarbeitet werden. 
    Mir ist bekannt, dass die erhobenen personenbezogenen Daten gelöscht werden, sobald dies 
    nach dem Forschungs- oder Statistikzweck möglich ist. Von dieser Löschung nicht betroffen 
    sind anonymisierte Daten, die keinen Rückschluss auf meine Person zulassen. <br>
    Ich bin auch damit einverstanden, dass die Studienergebnisse in anonymer Form 
    veröffentlicht werden. Mir ist bekannt, dass ich jederzeit mein Einverständnis ohne Angabe 
    von Gründen und ohne nachteilige Folgen für mich zurückziehen und eine Löschung der von 
    mir erhobenen Daten verlangen kann. Mir ist jedoch klar, dass eine Löschung bereits 
    anonymisierter Daten nicht mehr möglich sein wird. Mir ist bekannt, dass meine Angaben in 
    Übereinstimmung mit §4 BDSG behandelt werden.
    <br><br>
    Der Verantwortliche für diese Studie und die Datenerhebung ist:
    <br>
    {experimenter_in_charge} ({experimenter_in_charge_email}).
    <br><br>
    Der für diese Studie verantwortliche Datenschutzbeauftragte ist der Datenschutzbeauftragte 
    der Georg-August-Universität Göttingen, {privacy_officer}. <br>
    Datenschutzverstöße und -probleme kann ich jederzeit unter folgender E-Mail-Adresse melden:
    {privacy_officer_email}
    <br><br>
    Mir ist bekannt, dass ich bezogen auf die Verarbeitung meiner personenbezogenen Daten ein 
    Beschwerderecht bei einer Datenschutz-Aufsichtsbehörde (Landesbeauftragte für den 
    Datenschutz Niedersachsen, Prinzenstraße 5, 30159 Hannover) habe. Mir ist zudem bekannt, 
    dass ich ein Recht auf Auskunft über meine verarbeiteten personenbezogenen Daten habe, 
    einschließlich einer unentgeltlichen Kopie dieser Daten. Dieses Auskunftsrecht besteht 
    gegenüber dem genannten Verantwortlichen. Weiterhin ist mir bekannt, dass ich ein Recht 
    auf Berichtigung sowie auf Löschung meiner verarbeiteten personenbezogenen Daten habe. 
    Ich willige ein, dass meine Angaben in Übereinstimmung mit Art. 6 DSGVO behandelt werden.
    <br> <br>
    Ich habe diesbezüglich keine weiteren Fragen mehr und willige hiermit in die dargestellte 
    Untersuchung ein. Alle mich interessierenden Fragen wurden ausreichend geklärt.
    <br><br>
    <b>Notiz:</b> Wenn Sie auf 'Akzeptieren' klicken, wird das Experiment sofort starten. Klicken 
    Sie auf 'Ablehnen', um das Experiment zu beenden, ohne dass Ihre persönlichen Daten 
    aufgezeichnet werden.""",
    consent_reject_title="Consent: Rejected",
    consent_reject_icon="times-circle",
    # The following text needs a {study_email} placeholder!
    # language=HTML
    consent_reject_message="""Sie haben das Experiment abgebrochen.
    <br><br>
    Sie können diese Seite jetzt schließen.
    <br><br>
    Wenn Sie Fragen haben, schreiben Sie uns bitte eine Mail an 
    <span style="color: blue; ">{study_email}</span>""",
)

instruction = """

Vielen Dank, dass Sie sich bereit erklärt haben, an dieser Online-Studie zur Auswahl von Führungskräften teilzunehmen.

Das Online-Experiment wird so ablaufen, dass Sie im Folgenden die Rolle eines:r Angestellten in einem größeren 
Unternehmen übernehmen werden. Hierbei wird Ihnen zunächst die wirtschaftliche und soziale Situation des fiktiven 
Unternehmens erläutert, in dem Sie arbeiten. Bitte lesen Sie sich die Beschreibung der Situation gründlich durch. 
Versuchen Sie, sich die Situation genau vorzustellen und versetzen Sie sich so gut wie möglich in die Situation hinein.
 <br> <br>

Anschließend werden Ihnen dann die Profile von zwei Führungskräften präsentiert und Sie werden sich entscheiden müssen, 
für welche der beiden Führungskräfte Sie arbeiten wollen. Außerdem werden wir Sie darum bitten, Einschätzungen zu 
beiden Führungskräfte abzugeben.

Bitte achten Sie dabei darauf, dass Sie sich in einer möglichst ruhigen Umgebung befinden und bearbeiten Sie die 
Aufgaben gewissenhaft und sorgfältig, um eine hohe Datenqualität zu gewährleisten. <br>
"""

instruction_profil = """ Auf den nächsten beiden Seiten werden Ihnen nun die Profile der beiden Abteilungsleiter:innen präsentiert. Bei 
den Profilen handelt es sich um Interviews in Textform, welche im Vorfeld mit den Führungskräften geführt wurden. Bitte
 lesen Sie sich beide Profile aufmerksam durch. Anschließend werden wir Sie darum bitten, sich zwischen den beiden 
 Kandidat:innen zu entscheiden und einige Fragen bezüglich Ihrer Einschätzung dieser Führungskrafte zu beantworten. 
"""

# TODO: finish this text
instruction_profil2 = """ Im untenstehenden Text wird das Interview einer der beiden potentiellen Abteilungsleiter:innen 
dargestellt. Bitte lesen Sie sich dieses aufmerksam durch, im Folgenden werden wir Ihnen einige Fragen zu den 
Abteilungsleiter:innen stellen.  
"""

# sehr exakt an Huang, Curran, Keeney et al. (2012) gehalten
warning_original = """
Innerhalb dieser Studie werden hochentwickelte statistische Kontrollmethoden verwendet, um die 
Validität der Antworten zu überprüfen. Die Beantwortung ohne viel Aufwand führt zu einem 
Verlust von Credits.
"""
# gemäß Ward and Pond (2015)
warning_original_2 = """
Um die Qualität der Umfragedaten sicherzustellen, werden Ihre Antworten ausgefeilten 
statistischen Kontrollmethoden unterzogen. Antworten ohne großen Aufwand werden als Daten von 
geringer Qualität gekennzeichnet."""

warning_eigen = """
Um die Qualität der Umfragedaten sicherzustellen, werden Ihre Antworten mit komplexen 
statistischen Kontrollmethoden überprüft. Fahrlässige Antworten ohne Bemühung werden als Daten von 
geringer Qualität gekennzeichnet.
"""
manipulation_check1 = """
Ich wurde in der Einführung gewarnt, dass die fahrlässige Beantwortung der Aufgaben zu einer Verringerung der Vergütung führt
"""
# (Ja/Nein)

pref1 = """Ich glaube, dass ich auf einem hohen Leistungsniveau unter dieser Person arbeiten würde."""
pref2 = """Ich glaube, dass es mir gefallen würde, mit dieser Person zu arbeiten."""
pref3 = """Ich glaube, dass ich mit dieser Person auskommen würde."""
pref4 = """Ich glaube, dass ich diese Person bewundern würde."""
pref5 = """Ich glaube, dass der Arbeitsstil dieser Person zu meinem eigenen passen würde."""
pref6 = """Ich glaube, dass diese Person meiner idealen Abteilungsleitung ähnlich ist."""

quali1 = """Ich würde dieser Person folgen."""
quali2 = """Diese Person ist eine potentielle Abteilungsleitung."""
quali3 = """Mit dieser Person als Abteilungsleitung ist es möglich, das bestmögliche Ergebnis zu erzielen."""
quali4 = """Diese Person ist überzeugend."""
quali5 = """Diese Person ist kompetent."""
quali6 = """Diese Person ist verlässlich."""
quali7 = """Diese Person ist vertrauenswürdig."""
quali8 = """Diese Person ist für die Position der Abteilungsleitung geeignet."""

mc_1 = """
Bitte geben Sie an, wie kritisch Sie die eingangs beschriebene Situation für sich persönlich empfinden würden, wenn Sie Mitarbeiter:in in diesem Unternehmen wären.
"""

mc_2 = """
Wie viel Druck würden Sie persönlich empfinden, wenn Sie sich als Mitarbeiter:in eines Unternehmens in der eingangs beschriebenen Situation befinden würden?
"""

reason_open = """
Aus welchen Gründen haben Sie sich für die von Ihnen ausgewählte Führungskraft als Abteilungsleitung entschieden?
"""

attention_check1 ="""Ich glaube, dass ich die Studie aufmerksam bearbeite. Um zu zeigen das Sie aufmerksam lesen,
antworten Sie hier bitte mit einem Wert von eins."""

attention_check2 ="""Diese Frage dient der Überprüfung ihrer Aufmerksamkeit, bitte wählen Sie hier Antwortmöglichkeit drei aus."""

attention_check3 ="""Falls Sie weiterhin aufmerksam an der Studie arbeiten, geben Sie hier bitte "999" ein."""

suspicion_check = """
Was glauben Sie, war das Ziel dieser Studie?
"""

comments = """
Haben Sie noch weitere Anmerkungen?
"""



# Self-reported single item (SRSI) indicator Meade and Craig (2012) and Ward and Pond (2015)
srsi = """
Für diese Studie ist es von entscheidender Bedeutung, dass wir nur Antworten von Personen 
einbeziehen, die ihre volle Aufmerksamkeit dieser Studie gewidmet haben. 
Andernfalls könnten jahrelange Bemühungen (die der Forscher und die der anderen Teilnehmer) 
zunichte gemacht werden. Ungeachtet Ihrer Angabe, erhalten Sie auf jeden Fall eine Vergütung für 
diese Studie. <br> 
<b>Sollten wir Ihrer ehrlichen Meinung nach Ihre Daten in unseren Analysen dieser Studie 
verwenden?</b>
"""
# (seven-point Likert scale ranging from strongly disagree to strongly agree)

registration_page_content = dict(
    title="Registrierung",
    statustext="Um Ihre Registrierung zu abzuschließen, klicken Sie auf 'Weiter'.",
    instr_no_registration="Wir benötigen keine persönlichen Daten von Ihnen. "
                          "Sie können auf 'Weiter' klicken.",
    instr_registration="Bitte geben Sie die folgenden persönlichen Informationen ein.",
    first_name_instr="Bitte geben Sie Ihren Vornamen ein",
    last_name_instr="Bitte geben Sie Ihren Nachnamen ein",
    birth_date_instr="Bitte geben Sie Ihr Geburtsdatum ein",
    birth_date_pattern=r"^(0[1-9]|[12][0-9]|3[01])[-/.](0[1-9]|1[012])[-/.](19|20)\d\d$",
    birth_date_suffix="TT.MM.JJJJ",
    birth_date_match_hint="Dies ist der Match-Hinweis für das Feld Geburtsdatum.",
    email_instr="Bitte geben Sie Ihre E-Mail-Adresse ein",
    email_pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$",
    email_match_hint="Bitte geben Sie eine gültige E-Mail-Adresse ein.",
    iban_instr="Bitte geben Sie Ihre IBAN ein",
    iban_pattern=r"^DE\d{2}\s?([0-9a-zA-Z]{4}\s?){4}[0-9a-zA-Z]{2}$",
    iban_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    bic_instr="Bitte geben Sie Ihren BIC ein",
    bic_pattern=r"^[a-zA-Z]{6}[0-9a-zA-Z]{2}([0-9a-zA-Z]{3})?$",
    bic_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    phone_instr="Bitte geben Sie Ihre Telefonnummer ein",
    phone_pattern=r"^\+?(?:[0-9]\x20?){6,14}[0-9]$",
    phone_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    street_instr="Bitte geben Sie den Straßennamen ein",
    house_number_instr="Bitte geben Sie die Hausnummer ein",
    postal_code_instr="Bitte geben Sie die Postleitzahl ein",
    postal_code_pattern=r"^[0-9]{5}$",
    postal_code_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    city_instr="Bitte geben Sie den Stadtnamen ein",
    country_instr="Bitte geben Sie den Ländernamen ein",
    various_instr="Bitte geben Sie verschiedene Informationen ein",
    various_pattern=r"^..*$",  # Anything but empty
    various_match_hint="Fehler: Bitte überprüfen Sie Ihre Eingabe.",
    privacy_info="This is a dummy text for privacy information",
    repeated_title="Anscheinend haben Sie bereits an dem Experiment teilgenommen",
    repeated_text="This is a dummy text for the repeated participation page",
)

registration_selection_content = dict(
    title="Vergütung",
    statustext="Klicken Sie auf 'Weiter', wenn Sie eine Auswahl getroffen haben.",
    instr_selection="<b>Folgende Vergütungsoptionen stehen zur Auswahl:</b>",
    instr_choice="Bitte entscheiden Sie sich für eine Vergütungsoption",
    # The following option needs to be set to the number of options
    # in this dictionary. There can be more options in the dictionary
    # than are shown on the page. You can add configuration blocks for
    # more options and update the available_options setting, whenever
    # necessary
    available_options=5,
    show_option_1=True,
    option_1_instruction="<u>Teilnahme an der Geldverlosung: </u><br>"
                         "Wie zu Beginn der Studie angekündigt, können Sie an einer Verlosung von 20 x 10€ "
                         "teilnehmen."
                         " Um Sie im Falle eines Gewinnes kontaktieren zu können, benötigen wir "
                         "die Eingabe Ihrer E-Mail-Adresse auf der nächsten Seite.",
    option_1_label="Teilnahme an der Geldverlosung",
    option_1_register_name=False,
    option_1_register_birth_date=False,
    option_1_register_email=True,
    option_1_register_phone=False,
    option_1_register_iban=False,
    option_1_register_address=False,
    option_1_register_various=False,
    option_1_register_payout=False,
    show_option_2=True,
    option_2_instruction="<u>Keine Vergütung:</u><br>"
                         "Sie können sich gegen die Teilnahme an der Geldverlosung entscheiden. "
                         "In diesem Fall werden keine weiteren persönlichen Informationen "
                         "erfragt.<br><br>",
    option_2_label="Keine Vergütung",
    option_2_register_name=False,
    option_2_register_birth_date=False,
    option_2_register_email=False,
    option_2_register_phone=False,
    option_2_register_iban=False,
    option_2_register_address=False,
    option_2_register_various=False,
    option_2_register_payout=False,
    show_option_3=False,
    option_3_instruction="<b>3. VP-Stunde: </b>"
                         "Als göttinger Psychologie-Student/in, haben Sie die Möglichkeit, sich "
                         "mit X Versuchspersonenstunden für die Teilnahme an dieser Studie"
                         "vergüten zu lassen.",
    option_3_label="3. VP-Stunde",
    option_3_register_name=True,
    option_3_register_birth_date=False,
    option_3_register_email=True,
    option_3_register_phone=False,
    option_3_register_iban=False,
    option_3_register_address=False,
    option_3_register_various=False,
    option_3_register_payout=False,
    show_option_4=False,
    option_4_instruction="<b>4. Spende: </b>"
                         "Bei der Auswahl dieser Vergütungsoption, werden keinerlei persönliche"
                         "Angaben benötigt. Ein Pauschalbetrag von X € wird an Y pro Auswahl dieser"
                         "Option gespendet.",
    option_4_label="4. Spende",
    option_4_register_name=True,
    option_4_register_birth_date=False,
    option_4_register_email=True,
    option_4_register_phone=False,
    option_4_register_iban=False,
    option_4_register_address=False,
    option_4_register_various=False,
    option_4_register_payout=False,

    show_option_5=False,
    option_5_instruction="This is the instruction for option 5.",
    option_5_label="Itemlabel Option 5",
    option_5_register_name=True,
    option_5_register_birth_date=False,
    option_5_register_email=True,
    option_5_register_phone=False,
    option_5_register_iban=False,
    option_5_register_address=False,
    option_5_register_various=False,
    option_5_register_payout=False,
)

debrief = """
In dieser Studie wurden zwei Abteilungsleiter:innen vorgestellt, die jeweils einen unterschiedlichen Führungsstil 
darstellen: Einen aufgabenorientierten und einen mitarbeiterorientieren Führungsstil. Das Ziel der Studie ist es, 
herauszufinden, wie sich Situationen mit viel oder wenig Druck in verschiedenen Bereichen auf die Präferenzen für diese
 unterschiedlichen Führungsstile auswirken und wie die Abteilungsleiter:innen in den verschiedenen Situationen bewertet
 werden. <br> <br> 
 Falls Sie noch Fragen zu dieser Studie haben oder an den Studienergebnissen interessiert sind, dann kontaktieren Sie 
 uns bitte über die folgende E-Mail-Adresse: <br><br> <b> rollwage@psych.uni-goettingen.de </b> <br><br> <br>
 Ihr Studienteam unter der Leitung von <br><br>
 M. A. Soz. Johannes Rollwage<br><br>
 Abteilung für Wirtschafts- und Sozialpsychologie<br>
 Georg-Elias-Müller-Institut für Psychologie<br>
 Georg-August-Universität Göttingen<br>
 Goßlerstraße 14<br>
 37073 Göttingen<br>"""

prolific = """Das Experiment ist nun beendet.<br> <br>
Der Prolific-Code für diese Studie lautet: <b>16438E1B</b> """

