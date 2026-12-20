# -*- coding: utf-8 -*-

from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import anonymous_type_indication, subtype_indication


def classify(iToken, lObjects):
    """
    incomplete_subtype_indication ::=
        subtype_indication
      | anonymous_type_indication
    """

    if utils.is_next_token("type", iToken, lObjects):
        return anonymous_type_indication.classify(iToken, lObjects)
    return subtype_indication.classify(iToken, lObjects)
