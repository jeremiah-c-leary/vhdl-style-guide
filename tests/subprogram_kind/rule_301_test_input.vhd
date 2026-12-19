
package test is

  function my_func is new my_generic_func
    generic map (
      test => 2
    );

function my_func is new my_generic_func
    generic map (
      test => 2
    );

        function my_func is new my_generic_func
    generic map (
      test => 2
    );

  function my_func return integer;

end package test;

package body test is

function my_func is new my_generic_func
    generic map (
      test => 2
    );

    function my_func is new my_generic_func
    generic map (
      test => 2
    );

    function my_func return integer is
  begin
    return 1;
  end function;

function my_func return integer is
  begin
    return 1;
  end function;

end package body;
