"""Custom classes for participant registration and payout in Alfred 3

author: Christian Treffenstädt
updated: 2021-04-20

Todo: Add docstrings.

"""

import alfred3 as al

registration_page_content = dict(
    title="Participant Registration",
    statustext="Klick on 'Continue' to complete your registration.",

    instr_no_registration="We do not need any of your personal information.",
    instr_registration="Please enter the following personal information",

    first_name_instr="Please enter your first name",
    last_name_instr="Please enter your last name",

    birth_date_instr="Please enter your birth date",
    birth_date_pattern=r"^(0[1-9]|[12][0-9]|3[01])[-/.](0[1-9]|1[012])[-/.](19|20)\d\d$",
    birth_date_suffix="DD.MM.YYYY",
    birth_date_match_hint="This will be the match hint for the birth date field.",

    email_instr="Please enter your email address",
    email_pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$",
    email_match_hint="Please enter a valid email address.",

    iban_instr="Please enter your IBAN",
    iban_pattern=r"^DE\d{2}\s?([0-9a-zA-Z]{4}\s?){4}[0-9a-zA-Z]{2}$",
    iban_match_hint="Error: Please check your input.",

    bic_instr="Please enter your BIC",
    bic_pattern=r"^[a-zA-Z]{6}[0-9a-zA-Z]{2}([0-9a-zA-Z]{3})?$",
    bic_match_hint="Error: Please check your input.",

    phone_instr="Please enter your phone number",
    phone_pattern=r"^\+?(?:[0-9]\x20?){6,14}[0-9]$",
    phone_match_hint="Error: Please check your input.",

    street_instr="Please enter the street name",
    house_number_instr="Please enter the house number",

    postal_code_instr="Please enter the post code",
    postal_code_pattern=r"^[0-9]{5}$",
    postal_code_match_hint="Error: Please check your input.",

    city_instr="Please enter the city name",
    country_instr="Please enter the country name",

    various_instr="Please enter various information",
    various_pattern=r"^..*$",  # Anything but empty
    various_match_hint="Error: Please check your input.",

    privacy_info="This is a dummy text for privacy information",
    repeated_title="It seems you have already participated in this experiment",
    repeated_text="This is a dummy text for the repeated participation page",
)

registration_selection_content = dict(
    title="Select a Registration Option",
    instr_selection="This is a general selection instruction",
    instr_choice="This is the instruction for the selection element",

    # The following option needs to be set to the number of options
    # in this dictionary. There can be more options in the dictionary
    # than are shown on the page. You can add configuration blocks for
    # more options and update the available_options setting, whenever
    # necessary

    available_options=5,

    show_option_1=True,
    option_1_instruction="This is the instruction for option 1.",
    option_1_label="Itemlabel Option 1",
    option_1_register_name=True,
    option_1_register_birth_date=False,
    option_1_register_email=True,
    option_1_register_phone=False,
    option_1_register_iban=False,
    option_1_register_address=False,
    option_1_register_various=True,
    option_1_register_payout=False,

    show_option_2=True,
    option_2_instruction="This is the instruction for option 2.",
    option_2_label="Itemlabel Option 2",
    option_2_register_name=True,
    option_2_register_birth_date=False,
    option_2_register_email=True,
    option_2_register_phone=False,
    option_2_register_iban=False,
    option_2_register_address=False,
    option_2_register_various=False,
    option_2_register_payout=False,

    show_option_3=True,
    option_3_instruction="This is the instruction for option 3.",
    option_3_label="Itemlabel Option 3",
    option_3_register_name=True,
    option_3_register_birth_date=False,
    option_3_register_email=True,
    option_3_register_phone=False,
    option_3_register_iban=False,
    option_3_register_address=False,
    option_3_register_various=False,
    option_3_register_payout=False,

    show_option_4=True,
    option_4_instruction="This is the instruction for option 4.",
    option_4_label="Itemlabel Option 4",
    option_4_register_name=True,
    option_4_register_birth_date=False,
    option_4_register_email=True,
    option_4_register_phone=False,
    option_4_register_iban=False,
    option_4_register_address=False,
    option_4_register_various=False,
    option_4_register_payout=False,

    show_option_5=True,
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


class RegistrationPage(al.UnlinkedDataPage):
    """DocString is missing!"""

    name = "exp_registration"
    prefix_element_names = False
    register_name = False
    register_birth_date = False
    register_email = True
    register_phone = False
    register_iban = False
    register_address = False
    register_various = False
    register_payout = False
    content = None
    in_registration_section = False
    check_repeated = True
    version_specific = True

    def __init__(
        self,
        register_name: bool = None,
        register_birth_date: bool = None,
        register_email: bool = None,
        register_phone: bool = None,
        register_iban: bool = None,
        register_address: bool = None,
        register_various: bool = None,
        register_payout: bool = None,
        content: dict = None,
        in_registration_section: bool = None,
        check_repeated: bool = None,
        version_specific: bool = None,
        **kwargs,
    ):

        if self.name != "exp_registration":
            raise ValueError(
                "Property 'name' cannot be set for a RegistrationPage. For referencing "
                "purposes, the RegistrationPage is always named 'exp_registration'."
            )

        if "name" in kwargs:
            raise ValueError(
                "Argument 'name' cannot be set for a RegistrationPage. For referencing "
                "purposes, the RegistrationPage is always named 'exp_registration'."
            )

        if self.prefix_element_names:
            raise ValueError(
                "Property 'prefix_element_names' cannot be set for a RegistrationPage, as"
                "prefixes are added automatically."
            )

        if "prefix_element_names" in kwargs:
            raise ValueError(
                "Argument 'prefix_element_names' cannot be set for a RegistrationPage, as"
                "prefixes are added automatically."
            )

        super(RegistrationPage, self).__init__(
            **kwargs, prefix_element_names=False, name="exp_registration"
        )

        if register_name is not None:
            self.register_name = register_name

        if register_birth_date is not None:
            self.register_birth_date = register_birth_date

        if register_email is not None:
            self.register_email = register_email

        if register_phone is not None:
            self.register_phone = register_phone

        if register_iban is not None:
            self.register_iban = register_iban

        if register_address is not None:
            self.register_address = register_address

        if register_various is not None:
            self.register_various = register_various

        if register_payout is not None:
            self.register_payout = register_payout

        if content is not None:
            self.content = content

        if self.content is None:
            self.content = registration_page_content

        if in_registration_section is not None:
            self.in_registration_section = in_registration_section

        if check_repeated is not None:
            self.check_repeated = check_repeated

        if version_specific is not None:
            self.version_specific = version_specific

        if "title" not in kwargs:
            self.title = self.content["title"]

    def on_exp_access(self):
        # Todo: Create own custom RowLayout and pass to the following
        #       input elements.
        # Todo: Add description argument for all input elements. Add
        #       description placeholders to content

        self += al.TextEntry(
            name="exp_reg_first_name",
            leftlab=self.content["first_name_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.TextEntry(
            name="exp_reg_last_name",
            leftlab=self.content["last_name_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.RegEntry(
            name="exp_reg_date_of_birth",
            leftlab=self.content["birth_date_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["birth_date_pattern"],
            suffix=self.content["birth_date_suffix"],
            match_hint=self.content["birth_date_match_hint"],
        )

        self += al.RegEntry(
            name="exp_reg_email",
            leftlab=self.content["email_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["email_pattern"],
            match_hint=self.content["email_match_hint"],
        )

        self += al.RegEntry(
            name="exp_reg_phone",
            leftlab=self.content["phone_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["phone_pattern"],
            match_hint=self.content["phone_match_hint"],
        )

        self += al.RegEntry(
            name="exp_reg_iban",
            leftlab=self.content["iban_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["iban_pattern"],
            match_hint=self.content["iban_match_hint"],
        )

        self += al.RegEntry(
            name="exp_reg_bic",
            leftlab=self.content["bic_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["bic_pattern"],
            match_hint=self.content["bic_match_hint"],
        )

        self += al.TextEntry(
            name="exp_reg_street",
            leftlab=self.content["street_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.TextEntry(
            name="exp_reg_house_number",
            leftlab=self.content["house_number_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.RegEntry(
            name="exp_reg_postal_code",
            leftlab=self.content["postal_code_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["postal_code_pattern"],
            match_hint=self.content["postal_code_match_hint"],
        )

        self += al.TextEntry(
            name="exp_reg_city",
            leftlab=self.content["city_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.TextEntry(
            name="exp_reg_country",
            leftlab=self.content["country_instr"],
            force_input=True,
            layout=(4, 4),
        )

        self += al.RegEntry(
            name="exp_reg_various",
            leftlab=self.content["various_instr"],
            force_input=True,
            layout=(4, 4),
            pattern=self.content["various_pattern"],
            match_hint=self.content["various_match_hint"],
        )

    def on_each_show(self):
        self.exp.session_status = "participant registration"

        if self.register_name:
            self.exp_reg_first_name.should_be_shown = True
            self.exp_reg_last_name.should_be_shown = True
        else:
            self.exp_reg_first_name.should_be_shown = False
            self.exp_reg_last_name.should_be_shown = False

        if self.register_birth_date:
            self.exp_reg_date_of_birth.should_be_shown = True
        else:
            self.exp_reg_date_of_birth.should_be_shown = False

        if self.register_email:
            self.exp_reg_email.should_be_shown = True
        else:
            self.exp_reg_email.should_be_shown = False

        if self.register_phone:
            self.exp_reg_phone.should_be_shown = True
        else:
            self.exp_reg_phone.should_be_shown = False

        if self.register_iban:
            self.exp_reg_iban.should_be_shown = True
            self.exp_reg_bic.should_be_shown = True
        else:
            self.exp_reg_iban.should_be_shown = False
            self.exp_reg_bic.should_be_shown = False

        if self.register_address:
            self.exp_reg_street.should_be_shown = True
            self.exp_reg_house_number.should_be_shown = True
            self.exp_reg_postal_code.should_be_shown = True
            self.exp_reg_city.should_be_shown = True
            self.exp_reg_country.should_be_shown = True
        else:
            self.exp_reg_street.should_be_shown = False
            self.exp_reg_house_number.should_be_shown = False
            self.exp_reg_postal_code.should_be_shown = False
            self.exp_reg_city.should_be_shown = False
            self.exp_reg_country.should_be_shown = False

        if self.register_various:
            self.exp_reg_various.should_be_shown = True
        else:
            self.exp_reg_various.should_be_shown = False

    def on_close(self):

        if self.register_payout:
            self += al.Value(
                name="exp_reg_payout", value=self.exp.additional_data["payout"]
            )
            self.exp.additional_data["payout"] = "deleted"

        # Todo: Implement repeated participation check
        if self.check_repeated:
            # print(self.exp.all_unlinked_data)
            pass


class SelectionPage(al.NoDataPage):
    """DocString is missing!"""

    content = None

    def __init__(self, content: dict = None, **kwargs):
        if "name" in kwargs:
            raise ValueError(
                "Argument 'name' cannot be set for a RegistrationSelection page. For "
                "referencing purposes, RegistrationSelection is always named "
                "'exp_reg_selection'."
            )

        super(SelectionPage, self).__init__(**kwargs, name="exp_reg_selection")

        if content is not None:
            self.content = content

        if self.content is None:
            self.content = registration_selection_content

        if "title" not in kwargs:
            self.title = self.content["title"]

    def on_exp_access(self):
        self += al.Text(self.content["instr_selection"])

        item_labels = []

        for i in range(self.content["available_options"]):
            if self.content[f"show_option_{i+1}"]:
                self += al.Text(self.content[f"option_{i+1}_instruction"])
                item_labels.append(self.content[f"option_{i+1}_label"])

        self += al.SingleChoiceList(
            *item_labels,
            toplab=self.content["instr_choice"],
            name="registration_choice",
            force_input=True,
        )

    def on_each_hide(self):
        # Todo: Implement a simpler solution for accessing data in SingleChoices
        for key, value in self.registration_choice.data["registration_choice"].items():
            if "choice" in key and value == self.registration_choice.data["registration_choice"]["value"]:
                selection = key.replace("choice", "")

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_name = self.content[f"option_{selection}_register_name"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_birth_date = self.content[f"option_{selection}_register_birth_date"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_email = self.content[f"option_{selection}_register_email"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_phone = self.content[f"option_{selection}_register_phone"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_iban = self.content[f"option_{selection}_register_iban"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_address = self.content[f"option_{selection}_register_address"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_various = self.content[f"option_{selection}_register_various"]

        self.exp.root_section.all_pages[
            "exp_registration"
        ].register_payout = self.content[f"option_{selection}_register_payout"]
