# -*- coding: utf-8 -*-

import os
import unittest

from tests import utils
from vsg import vhdlFile
from vsg.rules import function

sTestDir = os.path.dirname(__file__)

lFile, eError = vhdlFile.utils.read_vhdlfile(os.path.join(sTestDir, "rule_012_test_input.vhd"))

lExpected = []
lExpected.append("")
utils.read_file(os.path.join(sTestDir, "rule_012_test_input.fixed.vhd"), lExpected)


class test_rule(unittest.TestCase):
    def setUp(self):
        self.oFile = vhdlFile.vhdlFile(lFile)
        self.assertIsNone(eError)

    def test_rule_012(self):
        oRule = function.rule_012()
        self.assertTrue(oRule)
        self.assertEqual(oRule.name, "function")
        self.assertEqual(oRule.identifier, "012")
        self.assertEqual(oRule.groups, ["alignment"])

        lExpected = [14, 16, 17, 18, 21, 26, 44, 49, 54]

        oRule.analyze(self.oFile)
        self.assertEqual(lExpected, utils.extract_violation_lines_from_violation_object(oRule.violations))

    def test_function_after_procedure_declaration(self):
        oFile = vhdlFile.vhdlFile(
            [
                "package pkg is",
                "  procedure proc;",
                "end package pkg;",
                "package body pkg is",
                "  function func return integer is",
                "    variable v : natural;",
                "    constant c   : natural;",
                "  begin",
                "    return 0;",
                "  end function func;",
                "end package body pkg;",
            ],
        )
        oRule = function.rule_012()
        oRule.analyze(oFile)
        self.assertEqual([7], utils.extract_violation_lines_from_violation_object(oRule.violations))

        oRule.clear_violations()
        oRule.fix(oFile)
        self.assertEqual("    constant c : natural;", oFile.get_lines()[7])

    def test_fix_rule_012(self):
        oRule = function.rule_012()

        oRule.fix(self.oFile)

        lActual = self.oFile.get_lines()

        self.assertEqual(lExpected, lActual)

        oRule.analyze(self.oFile)
        self.assertEqual(oRule.violations, [])
