.. include:: includes.rst

Interface List Rules
--------------------

interface_list_001
##################

|phase_1| |error| |structure| |structure_optional|

This rule checks for the optional trailing semicolon at the end of interface lists.
VHDL-2019 allows a semicolon after the last element of generic, port and subprogram parameter lists.

The default action is "remove", which keeps code compatible with earlier VHDL standards.

|configuring_optional_items_link|

Interface lists contained on a single line are controlled separately by the :code:`single_line_action` option:

* :code:`remove` (default) = Remove the trailing semicolon from single line interface lists.
* :code:`add` = Add a trailing semicolon to single line interface lists.
* :code:`ignore` = Do not check single line interface lists.

This allows :code:`action` to be set to :code:`add` without producing :code:`;)` on single line lists.

.. code-block:: yaml

   rule :
     interface_list_001:
        action: 'add'
        single_line_action: 'remove'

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
