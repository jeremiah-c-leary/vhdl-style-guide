
entity fifo is
  generic (
    type generic_data_type
  );
  port (
    data_in : generic_data_type
  );
end entity fifo;

architecture rtl of fifo is

  component buffer is
    generic (
        type generic_data_type
    );
    port (
        data_in : generic_data_type
    );
  end component buffer;

begin

  buf1 : buffer
    generic map (
        generic_data_type => std_logic
    )
    port map (
        data_in => '0'
    );

end architecture rtl;

package test_package is

  generic (
    type t_enum is (<>)
  );

end package;

package incomplete_types is

  generic (
    type t_none;
    type t_private is private;
    type t_scalar is <>;
    type t_discrete is (<>);
    type t_integer is range <>;
    type t_physical is units <>;
    type t_floating is range <> . <>;
    type t_array is array (natural range <>) of std_logic;
    type t_array_2 is array (type is (<>), 0 to 7, boolean) of type is private;
    type t_array_3 is array ((7 downto 0)) of std_logic_vector(7 downto 0);
    type t_access is access string;
    type t_access_2 is access type is private;
    type t_file is file of character;
    type t_file_2 is file of type is <>;
    constant c_width : natural
  );

end package;
