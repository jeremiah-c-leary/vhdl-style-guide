.. include:: includes.rst

Interface List Rules
--------------------

interface_list_001
##################

|phase_1| |error| |structure| |structure_optional|

This rule checks for the optional trailing semicolon at the end of interface lists.
VHDL-2019 allows a semicolon after the last element of generic, port, and subprogram parameter lists.

|configuring_optional_items_link|

The default action is :code:`remove`, which keeps code compatible with earlier VHDL standards.

**Violation**

.. code-block:: vhdl

   port (
     a : in    std_logic;
     b : out   std_logic;
   );

**Fix**

.. code-block:: vhdl

   port (
     a : in    std_logic;
     b : out   std_logic
   );

.. NOTE:: There is a configuration option :code:`single_line_action` which controls interface lists contained on a single line.
   The :code:`action` option only applies to interface lists which span multiple lines.
   This allows :code:`action` to be set to :code:`add` without adding semicolons to single line interface lists.

:code:`single_line_action` set to :code:`remove` (Default)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Violation**

.. code-block:: vhdl

   function func (a : integer; b : integer;) return integer;

**Fix**

.. code-block:: vhdl

   function func (a : integer; b : integer) return integer;

:code:`single_line_action` set to :code:`add`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

**Violation**

.. code-block:: vhdl

   function func (a : integer; b : integer) return integer;

**Fix**

.. code-block:: vhdl

   function func (a : integer; b : integer;) return integer;

:code:`single_line_action` set to :code:`ignore`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Single line interface lists are not checked, so the trailing semicolon is neither added nor removed.
