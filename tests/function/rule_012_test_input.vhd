
architecture RTL of FIFO is

  function func_1 (a : integer) return integer is
    constant c : integer;
    variable v : integer;
    file f     : something;
    alias a    : subtype_indicator is name;
    alias a    is name;
  begin
  end function func1;

  function func_1 (a : integer) return integer is
    constant c   : integer;
    variable v : integer;
    file f         : something;
    alias a: subtype_indicator is name;
    alias a         is name;

    -- Checking exclusions
    constant c_abc : integer;
    function my_func return integer is
      constant c_abc : integer;
    begin
    end function;
    constant c_abc : integer;
    type flag_pt is protected body
      variable flag : boolean;
    end protected body;

  begin
  end function func1;

  procedure proc_1 is
    constant c   : integer;
    variable v : integer;
    file f         : something;
  begin
  end procedure proc_1;

  -- Checking nested subprograms are only analyzed once
  function outer_sub return integer is

    variable o_short_v             : natural;
    variable o_medium_name_v : natural;

    function middle_sub return integer is

      variable m_short_v   : natural;
      variable m_medium_name_v : natural;

      function inner_sub return integer is

        variable short_v             : natural;
        variable medium_name_v : natural;

      begin
      end function;

    begin
    end function;

  begin
  end function outer_sub;

begin

end architecture RTL;
