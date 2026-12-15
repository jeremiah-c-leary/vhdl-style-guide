# -*- coding: utf-8 -*-

from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import anonymous_type_indication, type_mark


def classify(iToken, lObjects):
    """
    incomplete_type_mark ::=
        type_mark
      | anonymous_type_indication
    """

    if utils.is_next_token("type", iToken, lObjects):
        return anonymous_type_indication.classify(iToken, lObjects)
    return type_mark.classify(iToken, lObjects)
