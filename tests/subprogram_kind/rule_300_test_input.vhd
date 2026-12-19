
package test is

  procedure my_proc is new my_generic_proc
    generic map (
      test => 2
    );

procedure my_proc is new my_generic_proc
    generic map (
      test => 2
    );

        procedure my_proc is new my_generic_proc
    generic map (
      test => 2
    );

  procedure my_proc;

end package test;

package body test is

procedure my_proc is new my_generic_proc
    generic map (
      test => 2
    );

    procedure my_proc is new my_generic_proc
    generic map (
      test => 2
    );

    procedure my_proc is
  begin
    null;
  end procedure;

procedure my_proc is
  begin
    null;
  end procedure;

end package body;
