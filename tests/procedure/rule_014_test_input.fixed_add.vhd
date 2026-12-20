
architecture rtl of fifo is

  procedure proc is
  begin
  end proc;

  procedure proc is
  begin
  end proc;

  function func return integer is
  begin
  end func;

  function func return integer is
  begin
  end;

  procedure proc;

  function func return integer is
  begin
  end;

  procedure proc is

    function func return integer is
    begin
    end func;

  begin
  end proc;

  procedure proc is

    function func return integer is
    begin
    end func;

  begin
  end proc;

  procedure first_outer is
    procedure first_inner is
    begin
      null;
    end procedure first_inner;
  begin
    first_inner;
  end procedure first_outer;

  procedure second_outer is
    procedure second_inner is
    begin
      null;
    end procedure second_inner;
  begin
    second_inner;
  end procedure second_outer;

begin

end architecture rtl;
