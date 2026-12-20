# -*- coding: utf-8 -*-

from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import (
    anonymous_type_indication,
    discrete_range,
    index_constraint,
    index_subtype_definition,
)


def classify(iToken, lObjects):
    """
    array_index_incomplete_type ::=
        index_subtype_definition
      | index_constraint
      | anonymous_type_indication
    """

    if utils.is_next_token("type", iToken, lObjects):
        return anonymous_type_indication.classify(iToken, lObjects)

    if utils.are_next_consecutive_tokens([None, "range", "<>"], iToken, lObjects):
        return index_subtype_definition.classify(iToken, lObjects)

    if utils.is_next_token("(", iToken, lObjects):
        return index_constraint.classify(iToken, lObjects)

    # a discrete range written directly in the list, for example 0 to 7
    return discrete_range.classify_until([","], iToken, lObjects)
