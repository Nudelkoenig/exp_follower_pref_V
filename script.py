# -*- coding: utf-8 -*-
import alfred3 as al
from thesmuggler import smuggle
import random

import csv

content = smuggle("files/content.py")
screening = smuggle("files/exp_screening.py")
registration = smuggle("files/exp_registration.py")
informed_consent = smuggle("files/informed_consent.py")

exp = al.Experiment()


# Introduction
@exp.setup
def setup(exp):

    randomizer = al.ListRandomizer(
        ("hp_female_a_consfirst_choice", 12), ("hp_female_a_isfirst_choice", 12),
        ("hp_female_b_consfirst_choice", 12), ("hp_female_b_isfirst_choice", 12),
        ("hp_male_a_consfirst_choice", 12), ("hp_male_a_isfirst_choice", 12),
        ("hp_male_b_consfirst_choice", 12), ("hp_male_b_isfirst_choice", 12),
        ("lp_female_a_consfirst_choice", 12), ("lp_female_a_isfirst_choice", 12),
        ("lp_female_b_consfirst_choice", 12), ("lp_female_b_isfirst_choice", 12),
        ("lp_male_a_consfirst_choice", 12), ("lp_male_a_isfirst_choice", 12),
        ("lp_male_b_consfirst_choice", 12), ("lp_male_b_isfirst_choice", 12),
        ("mp_female_a_consfirst_choice", 12), ("mp_female_a_isfirst_choice", 12),
        ("mp_female_b_consfirst_choice", 12), ("mp_female_b_isfirst_choice", 12),
        ("mp_male_a_consfirst_choice", 12), ("mp_male_a_isfirst_choice", 12),
        ("mp_male_b_consfirst_choice", 12), ("mp_male_b_isfirst_choice", 12),
        ("hp_female_a_consfirst_rating", 12), ("hp_female_a_isfirst_rating", 12),
        ("hp_female_b_consfirst_rating", 12), ("hp_female_b_isfirst_rating", 12),
        ("hp_male_a_consfirst_rating", 12), ("hp_male_a_isfirst_rating", 12),
        ("hp_male_b_consfirst_rating", 12), ("hp_male_b_isfirst_rating", 12),
        ("lp_female_a_consfirst_rating", 12), ("lp_female_a_isfirst_rating", 12),
        ("lp_female_b_consfirst_rating", 12), ("lp_female_b_isfirst_rating", 12),
        ("lp_male_a_consfirst_rating", 12), ("lp_male_a_isfirst_rating", 12),
        ("lp_male_b_consfirst_rating", 12), ("lp_male_b_isfirst_rating", 12),
        ("mp_female_a_consfirst_rating", 12), ("mp_female_a_isfirst_rating", 12),
        ("mp_female_b_consfirst_rating", 12), ("mp_female_b_isfirst_rating", 12),
        ("mp_male_a_consfirst_rating", 12), ("mp_male_a_isfirst_rating", 12),
        ("mp_male_b_consfirst_rating", 12), ("mp_male_b_isfirst_rating", 12),
        exp=exp, mode="inclusive"
    )

    exp.condition = randomizer.get_condition()

    exp.exclusion_list = list(exp.read_csv_tolist("files/exclusion_list.csv"))


@exp.member
class ExpSection(al.Section):
    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False


@exp.member(of_section="ExpSection")
class LandingPage(al.Page):
    name = "landingpage"
    title = "Herzlich Willkommen zur Studie"

    def on_exp_access(self):
        self += al.Text(text=content.greeting, position="center")
        self += al.Alert(
            category="info",
            text="Hinweis: Bitte verwenden Sie für die Navigation durch diese Online-Studie ausschließlich die "
                 "Navigationsschaltfächen des Experiments! Die Verwendung der Navigationselemente Ihres Browers sorgt "
                 "dafür, dass Ihre Daten möglicherweise nicht gespeichert werden können! <br><br>"
                 "<i> Bitte klicken Sie auf 'Weiter', um die Studie zu starten. </i>",
        )


@exp.member(of_section="ExpSection")
class InformedConsentPage(informed_consent.InformedConsent):
    content = content.informed_consent_content


@exp.member(of_section="ExpSection")
class IdQuestion(al.Page):
    name = "ID"
    title = "Angabe Ihrer Prolific ID"

    def on_exp_access(self):
        self += al.TextEntry(
            leftlab="Bitte geben Sie hier Ihre Prolific ID ein.",
            force_input=True,
            name="prolific_ID",
        )


class InstructionPage(al.Page):
    name = "instruction"
    title = "Einleitung"

    def on_exp_access(self):
        self += al.Text(content.instruction)


class WarningPage(al.Page):
    name = "warning"
    title = "Einleitung"

    def on_exp_access(self):
        self += al.Text(content.warning_eigen)


@exp.member(of_section="ExpSection")
class InstructionSection(al.Section):
    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):
        self += InstructionPage()
        if self.exp.condition == "screening_with_warning":
            self += WarningPage()
        else:
            pass


# Task

@exp.member(of_section="ExpSection")
class TaskSection(al.Section):
    def validate_on_backward(self):
        pass
    allow_forward = True
    allow_backward = True
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):

        Scenariopage = al.Page(name="scenario_page", title="Beschreibung der Projektarbeit")

        lp_scenario = al.Text(
            text=(
                f"<b> Bitte versuchen Sie, sich in folgende Situation zu versetzen: </b><br><br>"
                f"Das Unternehmen, in welchem Sie beschäftigt sind, gehört schon seit langem zu den Marktführern in der"
                f" Branche. Die Ertrags- und Auftragslage sind hervorragend. Auch das Betriebsklima ist ausgezeichnet."
                f" Die Mitarbeiter:innen sind zufrieden, es gibt kaum Konflikte zwischen ihnen, der Krankenstand ist "
                f"niedrig und die Fluktuationsquote gering. <br><br>"
                f" Um die Position des Unternehmens als Marktführer zu festigen und auch zukünftig die "
                f"Wettbewerbsfähigkeit sicherzustellen, sollen zwei neue Abteilungen gegründet werden. In diesem Zuge"
                f" wird Ihre bisherige Arbeitsstelle in eine der beiden neuen Abteilungen verlegt werden. Die Aufgaben "
                f"und die Rahmenbedingungen unterscheiden sich dabei zwischen diesen beiden Abteilungen nicht. Es gibt "
                f"jedoch unterschiedliche Abteilungsleiter:innen. Der Erfolg der Abteilungen wird durch das Controlling"
                f" regelmäßig zum Jahresende überprüft. Als Kriterien werden hierzu die Verkaufszahlen des Teams, die "
                f"Effektivität der Arbeitsabläufe sowie die Mitarbeiterzufriedenheit und –motivation herangezogen."
                f"<br> <br>"
                f"Um den Erfolg der neuen Abteilungen zu maximieren, möchte die Unternehmensleitung gern Ihre Wünsche "
                f"und Vorstellungen hinsichtlich Ihrer Tätigkeit berücksichtigen. Sie werden gebeten, anzugeben, in"
                f" welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die Entscheidung zu "
                f"erleichtern, werden Ihnen die Abteilungsleiter:innen im Folgenden mit einem kurzen Text vorgestellt."
                f"<br><br>"
            ),
            name=f"lowpressure",
        )

        mp_scenario = al.Text(
                text=(
                    f"<b>Bitte versuchen Sie, sich in folgende Situation zu versetzen: </b> <br> <br>"
                    f"Das Unternehmen, in dem Sie beschäftigt sind, soll restrukturiert werden. In diesem Zuge wird die"
                    f" Abteilung, in der sie bisher gearbeitet haben, aufgelöst und auf zwei neue Abteilungen "
                    f"aufgeteilt. Die Aufgaben und die Rahmenbedingungen unterscheiden sich dabei zwischen diesen"
                    f" beiden Abteilungen nicht. Es gibt jedoch unterschiedliche Abteilungsleiter:innen. Der Erfolg "
                    f"der Abteilungen wird durch das Controlling regelmäßig zum Jahresende überprüft. Als Kriterien "
                    f"werden hierzu die Verkaufszahlen des Teams, die Effektivität der Arbeitsläufe sowie die "
                    f"Mitarbeiterzufriedenheit und -motivation herangezogen. <br> <br>"
                    f"Um den Erfolg der neuen Abteilungen zu maximieren, möchte die Unternehmensleitung gern Ihre "
                    f"Wünsche und Vorstellungen hinsichtlich Ihrer Tätigkeit berücksichtigen. Sie werden gebeten, "
                    f"anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die "
                    f"Entscheidung zu erleichtern, werden Ihnen die Abteilungsleiter:innen im Folgenden mit einem "
                    f"kurzen Text vorgestellt. <br><br>"
                ),
                name=f"neutral",
            )

        hp_scenario = al.Text(
                text=(
                    f"<b> Bitte versuchen Sie, sich in folgende Situation zu versetzen: </b>  <br><br>"
                    f"Das Unternehmen, in welchem Sie beschäftigt sind, ist durch zahlreiche Fehlinvestitionen tief in"
                    f" die roten Zahlen gerutscht. Auch das Betriebsklima ist schon seit langer Zeit sehr schlecht. "
                    f"Zwischen einigen Mitarbeiter:innen gibt es schwelende Konflikte, viele sind unzufrieden, der "
                    f"Krankenstand ist hoch und einige fähige und kompetente Kolleg:innen haben das Unternehmen bereits"
                    f" verlassen. <br><br>"
                    f"Es ist eine Restrukturierung geplant, welche die Zufriedenheit der Mitarbeiter:innen und damit das"
                    f" Betriebsklima verbessern sowie die drohende Insolvenz des Unternehmens abwenden soll. Im Zuge"
                    f" dieser Restrukturierungsmaßnahme wird Ihre bisherige Arbeitsstelle gestrichen und die "
                    f"Mitarbeiter*innen Ihrer Abteilung werden zwei anderen Abteilungen des Unternehmens angegliedert."
                    f" Die Aufgabe und die Rahmenbedingungen unterscheiden sich zwischen diesen Abteilungen nicht. Es "
                    f"gibt jedoch unterschiedliche Abteilungsleiter:innen. Über einen Zeitraum von einem Jahr sollen "
                    f"beide Abteilungen parallel arbeiten. Nach Ablauf des Jahres soll geprüft werden, wie erfolgreich"
                    f" die jeweiligen Abteilungen sind. Als Erfolgskriterien werden hierzu die Verkaufszahlen des Teams,"
                    f" die Effektivität der Arbeitsabläufe sowie die Mitarbeiterzufriedenheit und –motivation "
                    f"herangezogen. Der weniger erfolgreichen Abteilung drohen Rationalisierungsmaßnahmen, eventuell "
                    f"sogar die vollständige Auflösung. <br><br>"
                    f"Um den Erfolg der Restrukturierung zu maximieren, möchte die Unternehmensleitung gern Ihre "
                    f"Wünsche und Vorstellungen hinsichtlich Ihrer Tätigkeit berücksichtigen. Sie werden gebeten, "
                    f"anzugeben, in welcher der beiden Abteilungen Sie zukünftig mitarbeiten möchten. Um Ihnen die "
                    f"Entscheidung zu erleichtern, werden Ihnen die Abteilungsleiter:innen im Folgenden mit einem "
                    f"kurzen Text vorgestellt. <br><br>"
                ),
                name=f"highpressure",
            )

        if self.exp.condition == "lp_female_a_consfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_a_isfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_b_consfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_b_isfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_a_consfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_a_isfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_b_consfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_b_isfirst_choice":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_a_consfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_a_isfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_b_consfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_female_b_isfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_a_consfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_a_isfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_b_consfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "lp_male_b_isfirst_rating":
            Scenariopage += lp_scenario
        elif self.exp.condition == "mp_female_a_consfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_a_isfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_b_consfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_b_isfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_a_consfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_a_isfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_b_consfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_b_isfirst_choice":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_a_consfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_a_isfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_b_consfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_female_b_isfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_a_consfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_a_isfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_b_consfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "mp_male_b_isfirst_rating":
            Scenariopage += mp_scenario
        elif self.exp.condition == "hp_female_a_consfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_a_isfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_b_consfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_b_isfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_a_consfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_a_isfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_b_consfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_b_isfirst_choice":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_a_consfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_a_isfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_b_consfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_female_b_isfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_a_consfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_a_isfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_b_consfirst_rating":
            Scenariopage += hp_scenario
        elif self.exp.condition == "hp_male_b_isfirst_rating":
            Scenariopage += hp_scenario

        self += Scenariopage


@exp.member(of_section="ExpSection")
class ProfilSection(al.Section):
    def validate_on_backward(self):
        pass
    allow_forward = True
    allow_backward = True
    allow_jumpfrom = False
    allow_jumpto = False

    def on_exp_access(self):
        ProfilInstrpage = al.Page(name="Profil_instr_page", title="Informationen zu den Profilen der Führungskräfte")
        ProfilInstrpage += al.Text(text=content.instruction_profil, position="center")
        self += ProfilInstrpage

        Profilpage = al.Page(name="Profil_page", title="Beschreibung des:der ersten Abteilungsleiter:in")
        Profilpage += al.Text(text=content.instruction_profil2, position="center")

        Profilpage2 = al.Page(name="Profil_page2", title="Beschreibung des:der zweiten Abteilungsleiter:in")
        Profilpage2 += al.Text(text=content.instruction_profil2, position="center")

        profil_high_c_male = al.Text(
            text=(
                f" <b> Frage 2: Welche Prioritäten setzen Sie bei der Gruppenarbeit? </b><br>"
                f"Ich handle generell nach dem Motto: Das Team ist mein größtes Kapital. Mit ihm steht und fällt der "
                f"Erfolg. Meine Teammitglieder sollen sich wohlfühlen und erfolgreich arbeiten. Gegenüber meinen "
                f"Mitarbeitern betone ich stets, dass es wichtig ist, mit seiner Tätigkeit zufrieden zu sein. Wenn ich"
                f" sehe, dass jemand gute Arbeit geleistet hat, lobe ich denjenigen natürlich, um ihn zu motivieren. "
                f"Konfrontationen versuche ich zu vermeiden, damit die Stimmung im Team nicht umschlägt.<br><br>"
                f"<b> Frage 3: Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in "
                f"Ihrer Abteilung? </b><br>"
                f"Ich bin gern nah an meinem Team dran. Meine Mitarbeiter brauchen nicht zu zögern und können mit Ideen "
                f"oder Problemen jeder Art direkt zu mir kommen. Ich bin ein aufmerksamer Zuhörer. Was die "
                f"Rollenverteilung angeht, werde ich erst dann aktiv, wenn diese sich nicht während der Arbeit von "
                f"selbst ergibt.<br> <br>"
                f"<b> Frage 4: Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?</b><br>"
                f"Wenn Entscheidungen anstehen, hole ich alle Teammitglieder ins Boot und lasse sie mitwirken. Mich "
                f"interessiert, was sie zu den Angelegenheiten zu sagen haben und wie sie entscheiden würden, da sie "
                f"schließlich auch mit den Konsequenzen der Entscheidungen leben müssen. Manchmal könnte ich aber Dinge "
                f"schneller umsetzen, wenn ich nicht immer jeden Einzelnen informieren und die Möglichkeit zur "
                f"Diskussion bieten würde. <br><br>"
                 f"<b> Frage 5: Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?</b><br>"
                f"Generell lasse ich mein Team möglichst eigenständig arbeiten sowie kommunizieren und leite Aufgaben "
                f"bewusst wenig an. Ich bin der Meinung, das zahlt sich aus, da die Abteilung so am erfolgreichsten ist."
                f" Natürlich interessieren mich auch die zu erledigenden Aufgaben, aber ich kümmere mich generell eher"
                f" um die Rahmenbedingungen, damit mein Team optimal ausgestattet ist und seine Aufgaben aus eigener "
                f"Kraft schafft."
            ),
            name=f"profil_high_c_male",
        )

        profil_high_is_male = al.Text(
            text=(
                f" <b> Frage 2: Welche Prioritäten setzen Sie bei der Gruppenarbeit? </b><br>"
                f"Ich orientiere mich vor allem am Ziel der Abteilung. Über allem steht für mich, das rechtzeitige "
                f"Erfüllen der Aufgaben und dabei hohe Qualität zu garantieren. Mir ist wichtig, dass meine "
                f"Teammitglieder ihre Arbeit gern machen, aber die Bewältigung der Aufgaben steht für mich im "
                f"Vordergrund. So herrscht in meinem Team ohne weiteres Zutun eine zielbewusste Atmosphäre. "
                f"Arbeitszufriedenheit ist mir wichtig, doch ich lege nicht den Fokus darauf. Wenn Fehler auftreten, "
                f"thematisiere ich diese, damit sie nicht noch einmal vorkommen.<br><br>"
                f"<b> Frage 3: Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in "
                f"Ihrer Abteilung? </b><br>"
                f" Ich nehme meine Leitungsposition in der Abteilung ernst, schaffe es dadurch jedoch nicht immer, für "
                f"alles sofort zur Stelle zu sein. Bei der Arbeit sind meine Teammitglieder in erster Linie Kollegen "
                f"für mich. Ich spiele mich nicht als Chef auf, aber meinem Team ist klar, dass ich die Zügel in der "
                f"Hand habe. Ich vermeide Missverständnisse über meine Position, damit meine Abteilung die Ziele gut "
                f"erreicht.<br> <br>"
                f"<b> Frage 4: Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?</b><br>"
                f"Sind Entscheidungen zu treffen, höre ich mir an, was die anderen zu sagen haben und bedenke das. "
                f"Dennoch bin ich am Ende die Person, die die Entscheidung trifft. Ich kann mir nicht jedes Mal die Zeit"
                f" nehmen, meine Entscheidungen ausführlich zu erklären. Bevor ich handle, beziehe ich nicht immer mein"
                f" Team ein und das ist meiner Meinung nach auch nicht immer leistbar.<br><br>"
                f"<b> Frage 5: Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?</b><br>"
                f"In meiner Abteilung ist es klar geregelt, wie sich alle untereinander erreichen können und auf dem "
                f"Laufenden halten. Ich plane die Arbeitsabläufe im Detail und stelle einen genauen Plan dafür auf, "
                f"welche Aufgaben wie erledigt werden sollen, sodass alle zu jeder Zeit gut informiert sind. Auf diese "
                f"Weise mache ich es den Teammitgliedern einfach, sich nach den geplanten Arbeitsabläufen und Strategien"
                f" zu richten."
            ),
            name=f"profil_high_is_male",
        )

        profil_high_c_female = al.Text(
            text=(
                f" <b> Frage 2: Welche Prioritäten setzen Sie bei der Gruppenarbeit? </b><br>"
                f"Ich handle generell nach dem Motto: Das Team ist mein größtes Kapital. Mit ihm steht und fällt der "
                f"Erfolg. Meine Teammitglieder sollen sich wohlfühlen und erfolgreich arbeiten. Gegenüber meinen "
                f"Mitarbeitern betone ich stets, dass es wichtig ist, mit seiner Tätigkeit zufrieden zu sein. Wenn ich"
                f" sehe, dass jemand gute Arbeit geleistet hat, lobe ich denjenigen natürlich, um ihn zu motivieren. "
                f"Konfrontationen versuche ich zu vermeiden, damit die Stimmung im Team nicht umschlägt.<br><br>"
                f"<b> Frage 3: Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in "
                f"Ihrer Abteilung? </b><br>"
                f"Ich bin gern nah an meinem Team dran. Meine Mitarbeiter brauchen nicht zu zögern und können mit Ideen "
                f"oder Problemen jeder Art direkt zu mir kommen. Ich bin ein aufmerksamer Zuhörer. Was die "
                f"Rollenverteilung angeht, werde ich erst dann aktiv, wenn diese sich nicht während der Arbeit von "
                f"selbst ergibt.<br> <br>"
                f"<b> Frage 4: Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?</b><br>"
                f"Wenn Entscheidungen anstehen, hole ich alle Teammitglieder ins Boot und lasse sie mitwirken. Mich "
                f"interessiert, was sie zu den Angelegenheiten zu sagen haben und wie sie entscheiden würden, da sie "
                f"schließlich auch mit den Konsequenzen der Entscheidungen leben müssen. Manchmal könnte ich aber Dinge "
                f"schneller umsetzen, wenn ich nicht immer jeden Einzelnen informieren und die Möglichkeit zur "
                f"Diskussion bieten würde. <br><br>"
                f"<b> Frage 5: Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?</b><br>"
                f"Generell lasse ich mein Team möglichst eigenständig arbeiten sowie kommunizieren und leite Aufgaben "
                f"bewusst wenig an. Ich bin der Meinung, das zahlt sich aus, da die Abteilung so am erfolgreichsten ist."
                f" Natürlich interessieren mich auch die zu erledigenden Aufgaben, aber ich kümmere mich generell eher"
                f" um die Rahmenbedingungen, damit mein Team optimal ausgestattet ist und seine Aufgaben aus eigener "
                f"Kraft schafft."
            ),
            name=f"profil_high_c_female",
        )

        profil_high_is_female = al.Text(
            text=(
                f" <b> Frage 2: Welche Prioritäten setzen Sie bei der Gruppenarbeit? </b><br>"
                f"Ich orientiere mich vor allem am Ziel der Abteilung. Über allem steht für mich, das rechtzeitige "
                f"Erfüllen der Aufgaben und dabei hohe Qualität zu garantieren. Mir ist wichtig, dass meine "
                f"Teammitglieder ihre Arbeit gern machen, aber die Bewältigung der Aufgaben steht für mich im "
                f"Vordergrund. So herrscht in meinem Team ohne weiteres Zutun eine zielbewusste Atmosphäre. "
                f"Arbeitszufriedenheit ist mir wichtig, doch ich lege nicht den Fokus darauf. Wenn Fehler auftreten, "
                f"thematisiere ich diese, damit sie nicht noch einmal vorkommen.<br><br>"
                f"<b> Frage 3: Wie gestalten Sie das Verhältnis zu Ihren Teammitgliedern und die Rollenverteilung in "
                f"Ihrer Abteilung? </b><br>"
                f" Ich nehme meine Leitungsposition in der Abteilung ernst, schaffe es dadurch jedoch nicht immer, für "
                f"alles sofort zur Stelle zu sein. Bei der Arbeit sind meine Teammitglieder in erster Linie Kollegen "
                f"für mich. Ich spiele mich nicht als Chef auf, aber meinem Team ist klar, dass ich die Zügel in der "
                f"Hand habe. Ich vermeide Missverständnisse über meine Position, damit meine Abteilung die Ziele gut "
                f"erreicht.<br> <br>"
                f"<b> Frage 4: Wie treffen Sie wichtige Entscheidungen in Ihrer Abteilung?</b><br>"
                f"Sind Entscheidungen zu treffen, höre ich mir an, was die anderen zu sagen haben und bedenke das. "
                f"Dennoch bin ich am Ende die Person, die die Entscheidung trifft. Ich kann mir nicht jedes Mal die Zeit"
                f" nehmen, meine Entscheidungen ausführlich zu erklären. Bevor ich handle, beziehe ich nicht immer mein"
                f" Team ein und das ist meiner Meinung nach auch nicht immer leistbar.<br><br>"
                f"<b> Frage 5: Wie strukturieren Sie Arbeitsabläufe und die Kommunikation in Ihrem Team?</b><br>"
                f"In meiner Abteilung ist es klar geregelt, wie sich alle untereinander erreichen können und auf dem "
                f"Laufenden halten. Ich plane die Arbeitsabläufe im Detail und stelle einen genauen Plan dafür auf, "
                f"welche Aufgaben wie erledigt werden sollen, sodass alle zu jeder Zeit gut informiert sind. Auf diese "
                f"Weise mache ich es den Teammitgliedern einfach, sich nach den geplanten Arbeitsabläufen und Strategien"
                f" zu richten."
            ),
            name=f"profil_high_is_female",
        )

        name_male_a = al.Text(
            text=(
                f"<b>Herr A. Schmidt</b>"
            ), font_size=16,
            name=f"name_male_a",
        )

        name_male_b = al.Text(
            text=(
                f"<b>Herr C. Müller</b>"
            ), font_size=16,
            name=f"name_male_b",
        )

        name_female_a = al.Text(
            text=(
                f"<b>Frau A. Schmidt</b>"
            ), font_size=16,
            name=f"name_female_a",
        )

        name_female_b = al.Text(
            text=(
                f"<b>Frau C. Müller</b>"
            ), font_size=16,
            name=f"name_female_b",
        )

        cv_male_a = al.Text(
            text=(
                f"<b> Frage 1: Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang! </b> <br>"
                f"Ich bin 44 Jahre alt und lebe mit meiner Frau und unseren beiden Kindern in Erfurt. Nach meinem "
                f"Abitur habe ich 5 Jahre an der Universität in Leipzig Betriebswirtschaft studiert und den Abschluss "
                f"als Master of Business Administration erworben. Als Mitarbeiter einer Consulting-Firma habe ich dann "
                f"in verschiedenen Projekten mitgearbeitet und diese später auch hauptverantwortlich geleitet. "
                f"Inzwischen bin ich seit 11 Jahren im hiesigen Unternehmen tätig, davon seit 4 Jahren als Leiter "
                f"dieser Abteilung. <br>"
            ),
            name=f"cv_male_a",
        )

        cv_male_b = al.Text(
            text=(
                f"<b> Frage 1: Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang! </b> <br>"
                f"Ich lebe in Weimar, bin 42 Jahre alt, verheiratet und Vater eines Sohnes. Ich habe nach dem "
                f"Schulabschluss zunächst eine kaufmännische Ausbildung in einer mittelständischen Firma in Erfurt "
                f"absolviert, bei welcher ich dann auch 12 Jahre - zunächst als Mitarbeiter und später als Leiter einer"
                f" 10-köpfigen Abteilung - beschäftigt war. Während dieser Zeit habe ich außerdem ein berufsbegleitendes"
                f" Studium zum Betriebswirt in Erfurt abgeschlossen. Im hiesigen Unternehmen bin ich nunmehr seit 8 "
                f"Jahren beschäftigt und leite diese Abteilung seit 3 Jahren.<br>"
            ),
            name=f"cv_male_b",
        )
        cv_female_a = al.Text(
            text=(
                f"<b> Frage 1: Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang! </b> <br>"
                f"Ich bin 44 Jahre alt und lebe mit meinem Mann und unseren beiden Kindern in Erfurt. Nach meinem "
                f"Abitur habe ich 5 Jahre an der Universität in Leipzig Betriebswirtschaft studiert und den Abschluss "
                f"als Master of Business Administration erworben. Als Mitarbeiterin einer Consulting-Firma habe ich dann"
                f" in verschiedenen Projekten mitgearbeitet und diese später auch hauptverantwortlich geleitet. "
                f"Inzwischen bin ich seit 11 Jahren im hiesigen Unternehmen tätig, davon seit 4 Jahren als Leiterin "
                f"dieser Abteilung.<br>"
            ),
            name=f"cv_female_a",
        )

        cv_female_b = al.Text(
            text=(
                f"<b> Frage 1: Bitte machen Sie einige kurze Angaben zu Ihrer Person und Ihrem Werdegang! </b> <br>"
                f" Ich lebe in Weimar, bin 42 Jahre alt, verheiratet und Mutter eines Sohnes. Ich habe nach dem "
                f"Schulabschluss zunächst eine kaufmännische Ausbildung in einer mittelständischen Firma in Erfurt "
                f"absolviert, bei welcher ich dann auch 12 Jahre - zunächst als Mitarbeiterin und später als Leiterin "
                f"einer 10-köpfigen Abteilung - beschäftigt war. Während dieser Zeit habe ich außerdem ein "
                f"berufsbegleitendes Studium zur Betriebswirtin abgeschlossen. Im hiesigen Unternehmen bin ich nunmehr "
                f"seit 8 Jahren beschäftigt und leite diese Abteilung seit 3 Jahren. <br>"
            ),
            name=f"cv_female_b",
        )

        image_male_a = al.Image(
            path=self.exp.path / "files/male_a.jpg",
            font_size=8,
            name=f"image_male_a",
            align="center",
            width="narrow"
        )

        image_male_b = al.Image(
            path=self.exp.path / "files/male_b.jpg",
            font_size=8,
            name=f"image_male_b",
            align="center",
            width="narrow"
        )

        image_female_a = al.Image(
            path=self.exp.path / "files/female_a.jpg",
            font_size=6,
            name=f"image_female_a",
            align="center",
            width="narrow"
        )

        image_female_b = al.Image(
            path=self.exp.path / "files/female_b.png",
            font_size=8,
            name=f"image_female_b",
            align="center",
            width="narrow"
        )

        choice_labels_male_a = [
            "Herr A. Schmidt",
            "Herr C. Müller",
           ]

        choice_labels_male_b = [
            "Herr C. Müller",
            "Herr A. Schmidt",
           ]

        choice_labels_female_a = [
            "Frau A. Schmidt",
            "Frau C. Müller",
           ]

        choice_labels_female_b = [
            "Frau C. Müller",
            "Frau A. Schmidt",
           ]

        rating_labels = ["trifft überhaupt nicht zu <br> 1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "trifft vollkommen zu <br> 7"]

        Choicepage = al.Page(name="choice", title="Auswahl einer Führungskraft")
        Choicepage += al.Text(text=f"Bitte wählen Sie nun, aus den beiden vorgestellten Führungskräften, "
                                   f"den:die Kandidat:in aus, den:die Sie am liebsten als Abteilungsleiter:in"
                                   f" hätten. Sie haben die Möglichkeit, zu jeder Beschreibung zurückzugehen,"
                                   f" um sie noch einmal anzusehen.")

        Ratingpage1 = al.Page(name="rating1", title="Beurteilung der ersten Führungskraft")
        Ratingpage1 += al.Text(text=f"Bitte bewerten Sie im Folgenden die Kandidat:innen, die Ihnen vorgestellt wurden."
                                     f" Sie haben die Möglichkeit, zur Beschreibung jede:r Kandidat:in zurückzugehen, "
                                     f"um sie noch einmal anzusehen. Zur Beantwortung der Fragen steht Ihnen ein "
                                     f"siebenstufiges Antwortformat zur Verfügung von „trifft überhaupt nicht zu“ (1) "
                                     f"bis „trifft vollkommen zu“ (7).")


        Ratingpage2 = al.Page(name="rating2", title="Besurteilung der zweiten Führungskraft")
        Ratingpage2 += al.Text(
            text=f"Bitte bewerten Sie im Folgenden die Kandidat:innen, die Ihnen vorgestellt wurden."
                 f" Sie haben die Möglichkeit, zur Beschreibung jede:r Kandidat:in zurückzugehen, "
                 f"um sie noch einmal anzusehen. Zur Beantwortung der Fragen steht Ihnen ein "
                 f"siebenstufiges Antwortformat zur Verfügung von „trifft überhaupt nicht zu“ (1) "
                 f"bis „trifft vollkommen zu“ (7).")

        if self.exp.condition == "lp_female_a_consfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)

        elif self.exp.condition == "lp_female_a_isfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "lp_female_b_consfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "lp_female_b_isfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "lp_male_a_consfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "lp_male_a_isfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "lp_male_b_consfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "lp_male_b_isfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "lp_female_a_consfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "lp_female_a_isfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "lp_female_b_consfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "lp_female_b_isfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "lp_male_a_consfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "lp_male_a_isfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "lp_male_b_consfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "lp_male_b_isfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "mp_female_a_consfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "mp_female_a_isfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "mp_female_b_consfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "mp_female_b_isfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "mp_male_a_consfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "mp_male_a_isfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "mp_male_b_consfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "mp_male_b_isfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "mp_female_a_consfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "mp_female_a_isfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "mp_female_b_consfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "mp_female_b_isfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "mp_male_a_consfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "mp_male_a_isfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "mp_male_b_consfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "mp_male_b_isfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "hp_female_a_consfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "hp_female_a_isfirst_choice":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "hp_female_b_consfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "hp_female_b_isfirst_choice":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "hp_male_a_consfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "hp_male_a_isfirst_choice":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "hp_male_b_consfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "hp_male_b_isfirst_choice":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "hp_female_a_consfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "hp_female_a_isfirst_rating":
            Profilpage += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_a, image_female_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_a, image_female_a)
            Ratingpage2 += al.Stack(name_female_b, image_female_b)
        elif self.exp.condition == "hp_female_b_consfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_c_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_is_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "hp_female_b_isfirst_rating":
            Profilpage += al.Stack(name_female_b, image_female_b, cv_female_b, profil_high_is_female, position="left")
            Profilpage2 += al.Stack(name_female_a, image_female_a, cv_female_a, profil_high_c_female, position="left")
            Choicepage += al.Row(image_female_b, image_female_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_female_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_female_b, image_female_b)
            Ratingpage2 += al.Stack(name_female_a, image_female_a)
        elif self.exp.condition == "hp_male_a_consfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "hp_male_a_isfirst_rating":
            Profilpage += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_a, image_male_b)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_a,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_a, image_male_a)
            Ratingpage2 += al.Stack(name_male_b, image_male_b)
        elif self.exp.condition == "hp_male_b_consfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_c_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_is_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)
        elif self.exp.condition == "hp_male_b_isfirst_rating":
            Profilpage += al.Stack(name_male_b, image_male_b, cv_male_b, profil_high_is_male, position="left")
            Profilpage2 += al.Stack(name_male_a, image_male_a, cv_male_a, profil_high_c_male, position="left")
            Choicepage += al.Row(image_male_b, image_male_a)
            Choicepage += al.SingleChoiceBar(
                *choice_labels_male_b,
                name="choice",
                force_input=True,
                align="center",
            )
            Ratingpage1 += al.Stack(name_male_b, image_male_b)
            Ratingpage2 += al.Stack(name_male_a, image_male_a)

        Ratingpage1 += al.BarLabels(
            toplab=content.pref1, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref2, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref3, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference3_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref4, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference4_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.attention_check1, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="ac1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref5, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference5_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.pref6, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="preference6_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali1, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali2, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali3, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification3_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali4, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification4_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali5, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification5_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali6, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification6_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali7, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification7_1",
            force_input=True,
            align="center",
        )

        Ratingpage1 += al.Hline()
        Ratingpage1 += al.BarLabels(
            toplab=content.quali8, button_style="btn-outline-white"
        )
        Ratingpage1 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification8_1",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.BarLabels(
            toplab=content.pref1, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference1_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref2, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference2_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref3, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference3_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref4, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference4_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref5, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference5_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.pref6, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="preference6_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali1, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification1_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali2, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification2_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.attention_check2, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="ac2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali3, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification3_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali4, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification4_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali5, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification5_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali6, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification6_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali7, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification7_2",
            force_input=True,
            align="center",
        )

        Ratingpage2 += al.Hline()
        Ratingpage2 += al.BarLabels(
            toplab=content.quali8, button_style="btn-outline-white"
        )
        Ratingpage2 += al.SingleChoiceBar(
            *rating_labels,
            name="qualification8_2",
            force_input=True,
            align="center",
        )

        if self.exp.condition in ["lp_female_a_consfirst_choice", "lp_female_a_isfirst_choice",
                                  "lp_female_b_consfirst_choice", "lp_female_b_isfirst_choice",
                                  "lp_male_a_consfirst_choice", "lp_male_a_isfirst_choice",
                                  "lp_male_b_consfirst_choice", "lp_male_b_isfirst_choice",
                                  "mp_female_a_consfirst_choice", "mp_female_a_isfirst_choice",
                                  "mp_female_b_consfirst_choice", "mp_female_b_isfirst_choice",
                                  "mp_male_a_consfirst_choice", "mp_male_a_isfirst_choice",
                                  "mp_male_b_consfirst_choice", "mp_male_b_isfirst_choice",
                                  "hp_female_a_consfirst_choice", "hp_female_a_isfirst_choice",
                                  "hp_female_b_consfirst_choice", "hp_female_b_isfirst_choice",
                                  "hp_male_a_consfirst_choice", "hp_male_a_isfirst_choice",
                                  "hp_male_b_consfirst_choice", "hp_male_b_isfirst_choice"]:
            self += Profilpage
            self += Profilpage2
            self += Choicepage
            self += Ratingpage1
            self += Ratingpage2
        elif self.exp.condition in ["lp_female_a_consfirst_rating", "lp_female_a_isfirst_rating",
                                    "lp_female_b_consfirst_rating", "lp_female_b_isfirst_rating",
                                    "lp_male_a_consfirst_rating", "lp_male_a_isfirst_rating",
                                    "lp_male_b_consfirst_rating", "lp_male_b_isfirst_rating",
                                    "mp_female_a_consfirst_rating", "mp_female_a_isfirst_rating",
                                    "mp_female_b_consfirst_rating", "mp_female_b_isfirst_rating",
                                    "mp_male_a_consfirst_rating", "mp_male_a_isfirst_rating",
                                    "mp_male_b_consfirst_rating", "mp_male_b_isfirst_rating",
                                    "hp_female_a_consfirst_rating", "hp_female_a_isfirst_rating",
                                    "hp_female_b_consfirst_rating", "hp_female_b_isfirst_rating",
                                    "hp_male_a_consfirst_rating", "hp_male_a_isfirst_rating",
                                    "hp_male_b_consfirst_rating", "hp_male_b_isfirst_rating"]:
            self += Profilpage
            self += Profilpage2
            self += Ratingpage1
            self += Ratingpage2
            self += Choicepage


@exp.member(of_section="ExpSection")
class FQSection(al.Section):
    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False


@exp.member(of_section="FQSection")
class Reasonpage(al.Page):
    name = "reason"
    title = "Begründung der Wahl"

    def on_exp_access(self):

        self += al.TextArea(
            toplab=content.reason_open,
            name="reason_choice_open",
            force_input=True,
        )


@exp.member(of_section="FQSection")
class Reasonpage(al.Page):
    name = "suspicion_check"
    title = "Abschlussfragen 1"

    def on_exp_access(self):

        self += al.TextArea(
            toplab=content.suspicion_check,
            name="suspicion_open",
            force_input=True,
        )
        self += al.Hline()

        self += al.TextArea(
            toplab=content.attention_check3,
            name="ac3",
            force_input=False,
        )

        self += al.Hline()

        self += al.TextArea(
            toplab=content.comments,
            name="comments",
            force_input=False,
        )


@exp.member(of_section="FQSection")
class MCpage(al.Page):
    name = "manipulationchecks"
    title = "Abschlussfragen 2"

    def on_exp_access(self):

        self += al.Text(text = f"Am Anfang der Studie wurden Sie gebeten, sich in die Rolle eine:r Mitarbeiter:in eines"
                               f" Unternehmens hineinzuversetzen. Bitte erinnern Sie sich nochmal an die dort "
                               f"beschriebene Situation zurück und beantworten Sie dann die folgenden Fragen.")

        self += al.Hline()

        self += al.BarLabels(
            toplab=content.mc_1, button_style="btn-outline-white"
        )
        choice_labels = [
            "<b>gar nicht kritisch</b><br>1",
            "2",
            "3",
            "4",
            "<b>sehr kritisch</b><br>5",
        ]
        self += al.SingleChoiceBar(
            *choice_labels,
            # *choice,
            # toplab=top_labels,
            name="mc_crit_pers",
            force_input=True,
            align="center",
        )

        self += al.Hline()

        self += al.BarLabels(
            toplab=content.mc_2, button_style="btn-outline-white"
        )
        choice_labels = [
            "<b>gar keinen Druck</b><br>1",
            "2",
            "3",
            "4",
            "<b>sehr viel Druck</b><br>5",
        ]
        self += al.SingleChoiceBar(
            *choice_labels,
            # *choice,
            # toplab=top_labels,
            name="mc_pressure_pers",
            force_input=True,
            align="center",
        )


@exp.member(of_section="FQSection")
class FinalQuestionnaire5(al.Page):
    name = "finalquestionnaire_5"
    title = "Demographische Angaben"

    def on_exp_access(self):
        self += al.BarLabels(
            toplab="1. Bitte wählen Sie das Geschlecht aus, zu dem Sie sich zugehörig fühlen.", button_style="btn-outline-white"
        )
        choice_list = ["noch nicht ausgewählt", "weiblich", "männlich", "divers"]
        self += al.SingleChoiceList(
            *choice_list,
            name="gender",
            force_input=True,
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="2. Bitte geben Sie Ihr Alter an.", button_style="btn-outline-white"
        )
        self += al.NumberEntry(
            suffix="Jahre",
            name="age",
            force_input=True,
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="3. Bitte wählen Sie ihren höchsten Bildungsabschluss aus.", button_style="btn-outline-white"
        )
        choice_list = ["noch nicht ausgewählt", "Hauptschulabschluss", "Realschulabschluss/mittlere Reife", "Abitur/Fachhochschulreife", "Hochschulabschluss", "anderen"]
        self += al.SingleChoiceList(
            *choice_list,
            name="education",
            force_input=True,
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="4. Bitte geben Sie Ihre aktuelle (berufliche) Tätigkeit ein.", button_style="btn-outline-white"
        )
        self += al.TextEntry(
            force_input=False,
            name="employment",
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="5. Bitte geben Sie Ihre an wie viele Jahre Berufserfahrung Sie insgesamt haben.", button_style="btn-outline-white"
        )
        self += al.NumberEntry(
            suffix="Jahre",
            name="employment_experience",
            force_input=False,
        )

        self += al.Hline()
        self += al.BarLabels(
            toplab="6. Bitte geben Sie an wie viele Jahre beruflicher Erfahrung sie als Führungskraft haben.", button_style="btn-outline-white"
        )
        self += al.NumberEntry(
            suffix="Jahre",
            name="leadership_experience",
            force_input=False,
        )


@exp.member(of_section="ExpSection")
class EndSection(al.Section):
    allow_forward = True
    allow_backward = False
    allow_jumpfrom = False
    allow_jumpto = False


@exp.member(of_section="EndSection")
class FinalQuestionnaire3(al.Page):
    name = "seriousness"
    title = "Abschlussfrage"

    def on_exp_access(self):
        self += al.BarLabels(
            toplab=content.srsi, button_style="btn-outline-white"
        )
        choices = [
            "<b>starke Ablehnung</b> <br> 1",
            "Ablehnung <br> 2",
            "Eher Ablehnung <br> 3",
            "Weder noch <br> 4",
            "Eher Zustimmung <br> 5",
            "Zustimmung <br> 6",
            "<b>Starke Zustimmung</b> <br> 7",
        ]
        self += al.SingleChoiceBar(*choices, name="fq_srsi", force_input=True)


@exp.as_final_page
class EndPage(al.Page):
    name = "final_page"
    title = "Vielen Dank für Ihre Teilnahme!"

    def on_exp_access(self):
        self += al.Text(content.prolific)
        self += al.Text(":mortar_board:", font_size=70, align="center")
        self += al.Text(content.debrief)