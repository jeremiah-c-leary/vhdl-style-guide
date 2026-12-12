
architecture RTL of FIFO is

  procedure proc1 is
    constant   c : integer;
    variable  v  : integer;
    file     f   : something;
    alias a      is name;
    alias a      : subtype_indicator is name;
  begin
  end procedure proc1;

  procedure proc1 is
    constant   c    : integer;
    variable  v       : integer;
    file     f     : something;
    alias a is name;
    alias a             : subtype_indicator is name;
  begin
  end procedure proc1;

  procedure proc1 is
    -- Checking exclusions
    constant c_abc : integer;
    function my_func return integer is
      constant c_abc : integer;
    begin
    end function;
    constant c_abc : integer;
    type     flag_pt is protected body
      variable flag  : boolean;
    end protected body;
  begin
  end procedure proc1;

  function func1 return integer is
    constant   c    : integer;
    variable  v       : integer;
    file     f     : something;
  begin
  end function func1;

  -- Checking nested subprograms are only analyzed once
  procedure outer_sub is

    variable o_short_v             : natural;
    variable o_medium_name_v : natural;

    procedure middle_sub is

      variable m_short_v   : natural;
      variable m_medium_name_v : natural;

      procedure inner_sub is

        variable short_v             : natural;
        variable medium_name_v : natural;

      begin
      end procedure;

    begin
    end procedure;

  begin
  end procedure outer_sub;

begin

end architecture RTL;
