# -*- coding: utf-8 -*-

import os
import unittest

from tests import utils
from vsg import vhdlFile
from vsg.rules import interface_list

sTestDir = os.path.dirname(__file__)

lFile, eError = vhdlFile.utils.read_vhdlfile(os.path.join(sTestDir, "rule_001_test_input.vhd"))


def read_expected(sSuffix):
    lReturn = []
    lReturn.append("")
    utils.read_file(os.path.join(sTestDir, "rule_001_test_input.fixed_" + sSuffix + ".vhd"), lReturn)
    return lReturn


lExpected_add = read_expected("add")
lExpected_add_single_line_add = read_expected("add_single_line_add")
lExpected_add_single_line_ignore = read_expected("add_single_line_ignore")
lExpected_remove = read_expected("remove")


class test_rule(unittest.TestCase):
    def setUp(self):
        self.oFile = vhdlFile.vhdlFile(lFile)
        self.assertIsNone(eError)

    def create_rule(self, sAction, sSingleLineAction):
        oRule = interface_list.rule_001()
        oRule.action = sAction
        if sSingleLineAction is not None:
            oRule.single_line_action = sSingleLineAction
        return oRule

    def check_analyze(self, sAction, sSingleLineAction, lExpected):
        oRule = self.create_rule(sAction, sSingleLineAction)

        oRule.analyze(self.oFile)
        self.assertEqual(lExpected, utils.extract_violation_lines_from_violation_object(oRule.violations))

    def check_fix(self, sAction, sSingleLineAction, lExpected):
        oRule = self.create_rule(sAction, sSingleLineAction)

        oRule.fix(self.oFile)

        lActual = self.oFile.get_lines()

        self.assertEqual(lExpected, lActual)

        oRule.analyze(self.oFile)
        self.assertEqual(oRule.violations, [])

    def test_rule_001_defaults(self):
        oRule = interface_list.rule_001()
        self.assertTrue(oRule)
        self.assertEqual(oRule.name, "interface_list")
        self.assertEqual(oRule.identifier, "001")
        self.assertEqual(oRule.groups, ["structure", "structure::optional"])
        self.assertEqual(oRule.action, "remove")
        self.assertEqual(oRule.single_line_action, "remove")

    def test_rule_001_remove(self):
        self.check_analyze("remove", None, [5, 19, 28, 39])

    def test_fix_rule_001_remove(self):
        self.check_fix("remove", None, lExpected_remove)

    def test_rule_001_remove_single_line_ignore(self):
        self.check_analyze("remove", "ignore", [5, 19, 28])

    def test_rule_001_remove_single_line_add(self):
        self.check_analyze("remove", "add", [5, 19, 28, 44])

    def test_rule_001_add(self):
        self.check_analyze("add", None, [9, 15, 34, 39])

    def test_fix_rule_001_add(self):
        self.check_fix("add", None, lExpected_add)

    def test_rule_001_add_single_line_add(self):
        self.check_analyze("add", "add", [9, 15, 34, 44])

    def test_fix_rule_001_add_single_line_add(self):
        self.check_fix("add", "add", lExpected_add_single_line_add)

    def test_rule_001_add_single_line_ignore(self):
        self.check_analyze("add", "ignore", [9, 15, 34])

    def test_fix_rule_001_add_single_line_ignore(self):
        self.check_fix("add", "ignore", lExpected_add_single_line_ignore)
