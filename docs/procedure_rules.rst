.. include:: includes.rst

Procedure Rules
---------------

There are three forms a procedure:  with parameters, without parameters, and a package declaration:

**with parameters**

.. code-block:: vhdl

   procedure average_samples (
      constant a : in integer;
      signal b : in std_logic;
      variable c : in std_logic_vector(3 downto 0);
      signal d : out std_logic) is
   begin
   end procedure average_samples;

**without parameters**

.. code-block:: vhdl

   procedure average_samples is
   begin
   end procedure average_samples;

**package declaration**

.. code-block:: vhdl

   procedure average_samples;

   procedure average_samples (
      constant a : in integer;
      signal b : in std_logic;
      variable c : in std_logic_vector(3 downto 0);
      signal d : out std_logic);

procedure_001
#############

|phase_4| |error| |indent|

This rule checks the indent of the **procedure** keyword.

**Violation**

.. code-block:: vhdl

     procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
   end procedure average_samples;

**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
   end procedure average_samples;

procedure_002
#############

|phase_4| |error| |indent|

This rule checks the indent of the **begin** keyword.

**Violation**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
     begin
   end procedure average_samples;

**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
   end procedure average_samples;

procedure_003
#############

|phase_4| |error| |indent|

This rule checks the indent of the **end** keyword.

**Violation**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
     end procedure average_samples;

**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
   end procedure average_samples;

procedure_004
#############

|phase_4| |error| |indent|

This rule checks the indent of parameters.

**Violation**

.. code-block:: vhdl

   procedure average_samples (
   constant a : in integer;
       signal b : in std_logic;
      variable c : in std_logic_vector(3 downto 0);
    signal d : out std_logic ) is
   begin
   end procedure average_samples;

**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
   begin
   end procedure average_samples;

procedure_005
#############

|phase_4| |error| |indent|

This rule checks the indent of lines between the **is** and **begin** keywords

**Violation**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal d : out std_logic ) is
   variable var_1 : integer;
       variable var_1 : integer;
   begin
   end procedure average_samples;


**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal b : in std_logic;
     variable c : in std_logic_vector(3 downto 0);
     signal d : out std_logic ) is
     variable var_1 : integer;
     variable var_1 : integer;
   begin
   end procedure average_samples;

procedure_006
#############

|phase_4| |error| |indent|

This rule checks the indent of the closing parenthesis if it is on its own line.

**Violation**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal d : out std_logic
     ) is


**Fix**

.. code-block:: vhdl

   procedure average_samples (
     constant a : in integer;
     signal d : out std_logic
   ) is

procedure_007
#############

This rule has been moved to rule `procedure_507 <procedure_rules.html#procedure-507>`_.

procedure_008
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the **end** keyword has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   END;

   End procedure proc;

**Fix**

.. code-block:: vhdl

   end;

   end procedure proc;

procedure_009
#############

This rule has been deprecated and replaced with rule `subprogram_kind_500 <subprogram_kind_rules.html#subprogram-kind-500>`_.

procedure_010
#############

|phase_5| |error| |alignment|

This rule checks the identifiers for all declarations are aligned in the procedure declarative part.

|configuring_identifier_alignment_rules_link|

**Violation**

.. code-block:: vhdl

   variable var1 : natural;
   signal sig1 : natural;
   constant c_period : time;

**Fix**

.. code-block:: vhdl

   variable var1     : natural;
   signal   sig1     : natural;
   constant c_period : time;

procedure_011
#############

The function of this rule has been superseded and is handled by rule procedure_013.

procedure_012
#############

|phase_1| |error| |structure| |structure_optional|

This rule checks the **procedure** keyword exists in the closing of the procedure specification.

|configuring_optional_items_link|

**Violation**

.. code-block:: vhdl

   procedure proc is

   end proc;

**Fix**

.. code-block:: vhdl

   procedure proc is

   end procedure proc;

procedure_013
#############

|phase_1| |error| |structure|

This rule checks the structure of procedure specifications.

|configuring_subprogram_specification_statement_rules_link|

**Violation**

.. code-block:: vhdl

    procedure average_samples (num_samples : in integer; sample : out std_logic);

**Fix**

.. code-block:: vhdl

    procedure average_samples (
      num_samples : in integer;
      sample      : out std_logic
    );

procedure_014
#############

|phase_1| |error| |structure| |structure_optional|

This rule checks the procedure designator exists in the closing of the procedure specification.

|configuring_optional_items_link|

**Violation**

.. code-block:: vhdl

   procedure proc is

   end procedure;

**Fix**

.. code-block:: vhdl

   procedure proc is

   end procedure proc;

procedure_100
#############

This rule was deprecated and replaced with the following rules:

* :ref:`procedure_102`
* :ref:`procedure_103`
* :ref:`subprogram_body_100`

procedure_101
#############

|phase_2| |error| |whitespace|

This rule checks for a single space between the **end** and **procedure** keywords and procedure designator.

|configuring_whitespace_rules_link|

**Violation**

.. code-block:: vhdl

   end   procedure   average_samples;
   end   procedure;
   end   average_samples;

**Fix**

.. code-block:: vhdl

   end procedure average_samples;
   end procedure;
   end average_samples;

procedure_102
#############

|phase_2| |error| |whitespace|

This rule checks for a single space between the **procedure** keyword and the procedure designator.

|configuring_whitespace_rules_link|

**Violation**

.. code-block:: vhdl

   procedure    average_samples is

**Fix**

.. code-block:: vhdl

   procedure average_samples is

procedure_103
#############

|phase_2| |error| |whitespace|

This rule checks for a single space between the procedure designator and the open parenthesis.

|configuring_whitespace_rules_link|

**Violation**

.. code-block:: vhdl

   procedure average_samples    (
       constant a : in integer;
       signal d : out std_logic
     )    is

**Fix**

.. code-block:: vhdl

   procedure average_samples (
       constant a : in integer;
       signal d : out std_logic
     ) is

procedure_200
#############

|phase_3| |error| |blank_line|

This rule checks for blank lines or comments above the **procedure** keyword.

|configuring_previous_line_rules_link|

**Violation**

.. code-block:: vhdl

   architecture RTL of FIFO is
     procedure proc1 is


**Fix**

.. code-block:: vhdl

   architecture RTL of FIFO is

     procedure proc1 is

procedure_201
#############

This rule has been moved to rule `subprogram_body_201 <subprogram_body_rules.html#subprogram-body-201>`_.

procedure_202
#############

This rule has been moved to rule `subprogram_body_202 <subprogram_body_rules.html#subprogram-body-202>`_.

procedure_203
#############

This rule has been moved to rule `subprogram_body_203 <subprogram_body_rules.html#subprogram-body-203>`_.

procedure_204
#############

This rule has been moved to rule `subprogram_body_204 <subprogram_body_rules.html#subprogram-body-204>`_.

procedure_205
#############

This rule has been moved to rule `subprogram_body_205 <subprogram_body_rules.html#subprogram-body-205>`_.

procedure_401
#############

|phase_5| |error| |alignment|

This rule checks the colons are in the same column for all declarations in the procedure declarative part.

|configuring_keyword_alignment_rules_link|

**Violation**

.. code-block:: vhdl

   signal sig1: natural;
   variable var2  : natural;
   constant c_period : time;
   file my_test_input : my_file_type;

**Fix**

.. code-block:: vhdl

   signal sig1        : natural;
   variable var2      : natural;
   constant c_period  : time;
   file my_test_input : my_file_type;

procedure_410
#############

|phase_5| |error| |alignment|

This rule checks the alignment of the colon for each parameter in the procedure declaration.

|configuring_keyword_alignment_rules_link|

**Violation**

.. code-block:: vhdl

     procedure average_samples (
       constant a : in integer;
       signal d : out std_logic
     );

**Fix**

.. code-block:: vhdl

     procedure average_samples (
       constant a : in integer;
       signal d   : out std_logic
     );

procedure_411
#############

|phase_5| |error| |alignment|

This rule checks the alignment of **:=** operator for each parameter in the procedure declaration.

|configuring_keyword_alignment_rules_link|

**Violation**

.. code-block:: vhdl

     procedure average_samples (
       constant a : in integer := 0;
       signal d : out std_logic   := 'X';
     );

**Fix**

.. code-block:: vhdl

     procedure average_samples (
       constant a : in integer  := 0;
       signal d : out std_logic := 'X';
     );

procedure_412
#############

This rule has been superseded by rule `architecture_027 <architecture_rules.html#architecture-027>`_.

procedure_500
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the **procedure** keyword has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   PROCEDURE average_samples is

**Fix**

.. code-block:: vhdl

   procedure average_samples is

procedure_501
#############

|phase_6| |error| |case| |case_name|

This rule checks the procedure designator has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   procedure AVERAGE_SAMPLES is

**Fix**

.. code-block:: vhdl

   procedure average_samples is

procedure_502
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the **is** keyword has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   procedure average_samples IS

**Fix**

.. code-block:: vhdl

   procedure average_samples is

procedure_503
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the **begin** keyword has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   procedure average_samples is
   BEGIN

**Fix**

.. code-block:: vhdl

   procedure average_samples is
   begin

procedure_504
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the **end** keyword has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   END procedure average_samples;

**Fix**

.. code-block:: vhdl

   end procedure average_samples;

procedure_505
#############

This rule has been deprecated and replaced with rule `subprogram_kind_500 <subprogram_kind_rules.html#subprogram-kind-500>`_.

procedure_506
#############

|phase_6| |error| |case| |case_name|

This rule checks the procedure designator has proper case on the end procedure declaration.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

   end procedure AVERAGE_SAMPLES;

**Fix**

.. code-block:: vhdl

   end procedure average_samples;

procedure_507
#############

|phase_6| |error| |case|

This rule checks for consistent capitalization of procedure names.

**Violation**

.. code-block:: vhdl

   architecture rtl of fifo is

     procedure average_samples is
     begin
     end procedure average_samples

   begin

     Average_samples;

     PROC1 : process () is
     begin

        AVERAGE_SAMPLES;

     end process;

   end architecture rtl;

**Fix**

.. code-block:: vhdl

   architecture rtl of fifo is

     procedure average_samples is
     begin
     end procedure average_samples

   begin

     average_samples;

     PROC1 : process () is
     begin

        average_samples;

     end process;

   end architecture rtl;

procedure_508
#############

|phase_6| |error| |case| |case_name|

This rule checks that the parameter names have proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

  procedure my_proc (
    PARAM1 : in integer;
    PaRaM2 : out integer
  );

**Fix**

.. code-block:: vhdl

  procedure my_proc (
    param1 : in integer;
    param2 : out integer
  );

procedure_509
#############

|phase_6| |error| |case| |case_name|

This rule checks for consistent capitalization of parameter names within the subprogram body.

**Violation**

.. code-block:: vhdl

  procedure my_proc (
    param1 : in integer;
    param2 : out integer
  ) is
  begin

    SIG <= PARAM1 + PARAM2;

  end procedure my_proc;

**Fix**

.. code-block:: vhdl

  procedure my_proc (
    param1 : in integer;
    param2 : out integer
  ) is
  begin

    SIG <= param1 + param2;

  end procedure my_proc;

procedure_510
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the parameter direction has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

  procedure overflow (
    a : IN  integer;
    b : OUT integer
  );

**Fix**

.. code-block:: vhdl

  procedure overflow (
    a : in  integer;
    b : out integer
  );

procedure_511
#############

|phase_6| |error| |case| |case_keyword|

This rule checks the parameter class has proper case.

|configuring_uppercase_and_lowercase_rules_link|

**Violation**

.. code-block:: vhdl

  procedure my_func (
    a          : integer;
    VARIABLE b : integer;
    CONSTANT c : integer;
    SIGNAL   d : integer;
    FILE     e : file_type
  );

**Fix**

.. code-block:: vhdl

  procedure my_func (
    a          : integer;
    variable b : integer;
    constant c : integer;
    signal   d : integer;
    file     e : file_type
  );
