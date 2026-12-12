# -*- coding: utf-8 -*-

from vsg.vhdlFile.classify import (
    access_incomplete_type_definition,
    array_incomplete_type_definition,
    discrete_incomplete_type_definition,
    file_incomplete_type_definition,
    floating_incomplete_type_definition,
    integer_incomplete_type_definition,
    physical_incomplete_type_definition,
    private_incomplete_type_definition,
    scalar_incomplete_type_definition,
)


def detect(iToken, lObjects):
    """
    incomplete_type_definition ::=
        private_incomplete_type_definition
      | scalar_incomplete_type_definition
      | discrete_incomplete_type_definition
      | integer_incomplete_type_definition
      | physical_incomplete_type_definition
      | floating_incomplete_type_definition
      | array_incomplete_type_definition
      | access_incomplete_type_definition
      | file_incomplete_type_definition
    """

    for oProduction in (
        private_incomplete_type_definition,
        scalar_incomplete_type_definition,
        discrete_incomplete_type_definition,
        floating_incomplete_type_definition,
        integer_incomplete_type_definition,
        physical_incomplete_type_definition,
        array_incomplete_type_definition,
        access_incomplete_type_definition,
        file_incomplete_type_definition,
    ):
        iCurrent = oProduction.detect(iToken, lObjects)
        if iCurrent != iToken:
            return iCurrent

    return iToken
