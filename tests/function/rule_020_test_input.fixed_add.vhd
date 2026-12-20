
package fifo_pkg is

  function func_a (x : boolean) return boolean;

  function func_b (x : boolean) return boolean;

  procedure proc_a (x : boolean);

  procedure proc_b (x : boolean);

end package fifo_pkg;

package body fifo_pkg is

  function func_a (x : boolean) return integer is
  begin
  end function func_a;

  function func_b (x : boolean) return integer is
  begin
  end function func_b;

  function func_a (x : boolean) return integer is
  begin
  end function func_a;

  function func_b (x : boolean) return integer is
  begin
  end function func_b;

  procedure proc_a (x : boolean) is
  begin
  end procedure proc_a;

  procedure proc_b (x : boolean) is
  begin
  end procedure proc_b;

  procedure proc_a (x : boolean) is
  begin
  end procedure;

  procedure proc_b (x : boolean) is
  begin
  end procedure;

  function first_outer return integer is
    function first_inner return integer is
    begin
      return 5;
    end function first_inner;
  begin
    return first_inner;
  end function first_outer;

  function second_outer return integer is
    function second_inner return integer is
    begin
      return 5;
    end function second_inner;
  begin
    return second_inner;
  end function second_outer;

end package body fifo_pkg;
