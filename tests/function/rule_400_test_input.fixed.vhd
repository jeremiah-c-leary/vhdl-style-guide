
package FIFO_PKG is

  function AVERAGE_SAMPLES return integer;

  function AVERAGE_SAMPLES (constant a  : in integer; signal b  : in std_logic; variable c  : in std_logic; file d : text) return integer;

  function AVERAGE_SAMPLES (
    constant a : in integer;
    signal b   : in std_logic;
    variable c : in std_logic;
    file d     : text;
    some_sig   : inout t_some_type) return integer;

  -- Violations below this line

  function AVERAGE_SAMPLES (
    constant a   : in integer;
    signal b     : in std_logic;
    variable ccc : in std_logic;
    file d       : text;
    some_sig     : inout t_some_type) return integer;

end package FIFO_PKG;

package body FIFO_PKG is

  function AVERAGE_SAMPLES (
    constant a : in integer;
    signal b   : in std_logic;
    variable c : in std_logic;
    file d     : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

  -- Violations below this line

  function AVERAGE_SAMPLES (
    constant a   : in integer;
    signal b     : in std_logic;
    variable ccc : in std_logic;
    file d       : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

end package body FIFO_PKG;

architecture RTL of ENT is

  function AVERAGE_SAMPLES (
    constant a : in integer;
    signal b   : in std_logic;
    variable c : in std_logic;
    file d     : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

  -- Violations below this line

  function AVERAGE_SAMPLES (
    constant a   : in integer;
    signal b     : in std_logic;
    variable ccc : in std_logic;
    file d       : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

begin

  TEST_PROCESS : process

  function AVERAGE_SAMPLES (
    constant a : in integer;
    signal b   : in std_logic;
    variable c : in std_logic;
    file d     : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

  -- Violations below this line

  function AVERAGE_SAMPLES (
    constant a   : in integer;
    signal b     : in std_logic;
    variable ccc : in std_logic;
    file d       : text) return integer is
  begin
  end function AVERAGE_SAMPLES;

  begin

  end process TEST_PROCESS;

end architecture RTL;

package FIFO_PKG is

  function AVERAGE_SAMPLES (constant a : in integer;
                             signal b  : in std_logic;
                             file d    : text) return integer;

  -- Violations below this line

  function AVERAGE_SAMPLES (constant a    : in integer;
                             signal b     : in std_logic;
                             variable ccc : in std_logic) return integer;

end package FIFO_PKG;
