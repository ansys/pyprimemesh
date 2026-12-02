# Copyright © 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

""" Auto-generated file. DO NOT MODIFY """
import enum
from typing import Dict, Any, Union, List, Iterable
from ansys.meshing.prime.internals.comm_manager import CommunicationManager
from ansys.meshing.prime.internals import utils
from ansys.meshing.prime.autogen.coreobject import *
import numpy as np

from ansys.meshing.prime.params.primestructs import *

class JoinSeparateMethod(enum.IntEnum):
    """Join separation method to handle separated overlapped zonelets.
    """
    KEEPNONE = 0
    """Remove both overlapping zonelets after joining."""
    KEEPONE = 1
    """Keep one overlap zonelets after joining."""
    KEEPBOTH = 2
    """Keep both overlapping zonelets after joining."""

class StitchType(enum.IntEnum):
    """Stitch type depending on nature of surface boundary edges to be stitched.
    """
    ALLALL = 0
    """Stitch surfaces at boundary edges."""
    FREEFREE = 1
    """Stitch surfaces at free boundary edges."""

class MergeNodeType(enum.IntEnum):
    """Type of nodes to be merged.
    """
    ALLALL = 0
    """Merge any type of nodes with any type of nodes."""
    FREEFREE = 1
    """Merge only free nodes with free nodes."""

class FuseOption(enum.IntEnum):
    """Type to specify treatment of surfaces for fusing.
    """
    NONE = 0
    """No action to be taken for surfaces being fused."""
    TRIMONESIDE = 3
    """Delete faces to be fused on one side and merge nodes to be fused at middle locations (works only within a single part)."""
    TRIMTWOSIDES = 4
    """Delete faces to be fused on both sides and merge nodes to be fused at middle locations (works only within a single part)."""

class FuseType(enum.IntEnum):
    """Type of fuse operation to perform.
    """
    SURFACEONLY = 0
    """Fuses surface overlaps based on input parameters.

    **This is a beta parameter**. **The behavior and name may change in the future**."""
    SURFACEANDEDGES = 1
    """Fuses surface and edge overlaps based on input parameters.

    **This is a beta parameter**. **The behavior and name may change in the future**."""
    EDGESONLY = 2
    """Fuses edge overlaps based on input parameters.

    **This is a beta parameter**. **The behavior and name may change in the future**."""
    FREEEDGESONLY = 3
    """Fuses free edge overlaps based on input parameters.

    **This is a beta parameter**. **The behavior and name may change in the future**."""

class OverlapPairs(CoreObject):
    """Provides ids of a pair of overlapping face zonelets.

    Parameters
    ----------
    model : Model
        Model to create a ``OverlapPairs`` object with default parameters.
    zone_id0 : int, optional
        Id of one overlapping face zonelet.
    zone_id1 : int, optional
        Id of other overlapping face zonelet.
    json_data : dict, optional
        JSON dictionary to create a ``OverlapPairs`` object with provided parameters.

    Examples
    --------
    >>> overlap_pairs = prime.OverlapPairs(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            zone_id0 : int,
            zone_id1 : int):
        self._zone_id0 = zone_id0
        self._zone_id1 = zone_id1

    def __init__(
            self,
            model: CommunicationManager=None,
            zone_id0 : int = None,
            zone_id1 : int = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``OverlapPairs`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``OverlapPairs`` object with default parameters.
        zone_id0 : int, optional
            Id of one overlapping face zonelet.
        zone_id1 : int, optional
            Id of other overlapping face zonelet.
        json_data : dict, optional
            JSON dictionary to create a ``OverlapPairs`` object with provided parameters.

        Examples
        --------
        >>> overlap_pairs = prime.OverlapPairs(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["zoneId0"] if "zoneId0" in json_data else None,
                json_data["zoneId1"] if "zoneId1" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [zone_id0, zone_id1])
            if all_field_specified:
                self.__initialize(
                    zone_id0,
                    zone_id1)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "OverlapPairs")
                    json_data = param_json["OverlapPairs"] if "OverlapPairs" in param_json else {}
                    self.__initialize(
                        zone_id0 if zone_id0 is not None else ( OverlapPairs._default_params["zone_id0"] if "zone_id0" in OverlapPairs._default_params else (json_data["zoneId0"] if "zoneId0" in json_data else None)),
                        zone_id1 if zone_id1 is not None else ( OverlapPairs._default_params["zone_id1"] if "zone_id1" in OverlapPairs._default_params else (json_data["zoneId1"] if "zoneId1" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            zone_id0 : int = None,
            zone_id1 : int = None):
        """Set the default values of the ``OverlapPairs`` object.

        Parameters
        ----------
        zone_id0 : int, optional
            Id of one overlapping face zonelet.
        zone_id1 : int, optional
            Id of other overlapping face zonelet.
        """
        args = locals()
        [OverlapPairs._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``OverlapPairs`` object.

        Examples
        --------
        >>> OverlapPairs.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in OverlapPairs._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._zone_id0 is not None:
            json_data["zoneId0"] = self._zone_id0
        if self._zone_id1 is not None:
            json_data["zoneId1"] = self._zone_id1
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "zone_id0 :  %s\nzone_id1 :  %s" % (self._zone_id0, self._zone_id1)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def zone_id0(self) -> int:
        """Id of one overlapping face zonelet.
        """
        return self._zone_id0

    @zone_id0.setter
    def zone_id0(self, value: int):
        self._zone_id0 = value

    @property
    def zone_id1(self) -> int:
        """Id of other overlapping face zonelet.
        """
        return self._zone_id1

    @zone_id1.setter
    def zone_id1(self, value: int):
        self._zone_id1 = value

class OverlapSearchResults(CoreObject):
    """Provides ids of a pair of overlapping face zonelets.

    Parameters
    ----------
    model : Model
        Model to create a ``OverlapSearchResults`` object with default parameters.
    n_pairs : int, optional
        Number of pairs.
    overlap_pairs : List[OverlapPairs], optional
        Ids corresponding to pairs of overlapping face zonelets.
    error_code : ErrorCode, optional
        Error Code associated with failure of operation.
    json_data : dict, optional
        JSON dictionary to create a ``OverlapSearchResults`` object with provided parameters.

    Examples
    --------
    >>> overlap_search_results = prime.OverlapSearchResults(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            n_pairs : int,
            overlap_pairs : List[OverlapPairs],
            error_code : ErrorCode):
        self._n_pairs = n_pairs
        self._overlap_pairs = overlap_pairs
        self._error_code = ErrorCode(error_code)

    def __init__(
            self,
            model: CommunicationManager=None,
            n_pairs : int = None,
            overlap_pairs : List[OverlapPairs] = None,
            error_code : ErrorCode = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``OverlapSearchResults`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``OverlapSearchResults`` object with default parameters.
        n_pairs : int, optional
            Number of pairs.
        overlap_pairs : List[OverlapPairs], optional
            Ids corresponding to pairs of overlapping face zonelets.
        error_code : ErrorCode, optional
            Error Code associated with failure of operation.
        json_data : dict, optional
            JSON dictionary to create a ``OverlapSearchResults`` object with provided parameters.

        Examples
        --------
        >>> overlap_search_results = prime.OverlapSearchResults(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["nPairs"] if "nPairs" in json_data else None,
                [OverlapPairs(model = model, json_data = data) for data in json_data["overlapPairs"]] if "overlapPairs" in json_data else None,
                ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None))
        else:
            all_field_specified = all(arg is not None for arg in [n_pairs, overlap_pairs, error_code])
            if all_field_specified:
                self.__initialize(
                    n_pairs,
                    overlap_pairs,
                    error_code)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "OverlapSearchResults")
                    json_data = param_json["OverlapSearchResults"] if "OverlapSearchResults" in param_json else {}
                    self.__initialize(
                        n_pairs if n_pairs is not None else ( OverlapSearchResults._default_params["n_pairs"] if "n_pairs" in OverlapSearchResults._default_params else (json_data["nPairs"] if "nPairs" in json_data else None)),
                        overlap_pairs if overlap_pairs is not None else ( OverlapSearchResults._default_params["overlap_pairs"] if "overlap_pairs" in OverlapSearchResults._default_params else [OverlapPairs(model = model, json_data = data) for data in (json_data["overlapPairs"] if "overlapPairs" in json_data else None)]),
                        error_code if error_code is not None else ( OverlapSearchResults._default_params["error_code"] if "error_code" in OverlapSearchResults._default_params else ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            n_pairs : int = None,
            overlap_pairs : List[OverlapPairs] = None,
            error_code : ErrorCode = None):
        """Set the default values of the ``OverlapSearchResults`` object.

        Parameters
        ----------
        n_pairs : int, optional
            Number of pairs.
        overlap_pairs : List[OverlapPairs], optional
            Ids corresponding to pairs of overlapping face zonelets.
        error_code : ErrorCode, optional
            Error Code associated with failure of operation.
        """
        args = locals()
        [OverlapSearchResults._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``OverlapSearchResults`` object.

        Examples
        --------
        >>> OverlapSearchResults.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in OverlapSearchResults._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._n_pairs is not None:
            json_data["nPairs"] = self._n_pairs
        if self._overlap_pairs is not None:
            json_data["overlapPairs"] = [data._jsonify() for data in self._overlap_pairs]
        if self._error_code is not None:
            json_data["errorCode"] = self._error_code
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "n_pairs :  %s\noverlap_pairs :  %s\nerror_code :  %s" % (self._n_pairs, '[' + ''.join('\n' + str(data) for data in self._overlap_pairs) + ']', self._error_code)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def n_pairs(self) -> int:
        """Number of pairs.
        """
        return self._n_pairs

    @n_pairs.setter
    def n_pairs(self, value: int):
        self._n_pairs = value

    @property
    def overlap_pairs(self) -> List[OverlapPairs]:
        """Ids corresponding to pairs of overlapping face zonelets.
        """
        return self._overlap_pairs

    @overlap_pairs.setter
    def overlap_pairs(self, value: List[OverlapPairs]):
        self._overlap_pairs = value

    @property
    def error_code(self) -> ErrorCode:
        """Error Code associated with failure of operation.
        """
        return self._error_code

    @error_code.setter
    def error_code(self, value: ErrorCode):
        self._error_code = value

class ConnectResults(CoreObject):
    """Results associated with the connection operations.

    Parameters
    ----------
    model : Model
        Model to create a ``ConnectResults`` object with default parameters.
    error_code : ErrorCode, optional
        Error Code associated with failure of operation.
    warning_codes : List[WarningCode], optional
        Warning codes associated with the operation.
    json_data : dict, optional
        JSON dictionary to create a ``ConnectResults`` object with provided parameters.

    Examples
    --------
    >>> connect_results = prime.ConnectResults(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            error_code : ErrorCode,
            warning_codes : List[WarningCode]):
        self._error_code = ErrorCode(error_code)
        self._warning_codes = warning_codes

    def __init__(
            self,
            model: CommunicationManager=None,
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``ConnectResults`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``ConnectResults`` object with default parameters.
        error_code : ErrorCode, optional
            Error Code associated with failure of operation.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the operation.
        json_data : dict, optional
            JSON dictionary to create a ``ConnectResults`` object with provided parameters.

        Examples
        --------
        >>> connect_results = prime.ConnectResults(model = model)
        """
        if json_data:
            self.__initialize(
                ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None),
                [WarningCode(data) for data in json_data["warningCodes"]] if "warningCodes" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [error_code, warning_codes])
            if all_field_specified:
                self.__initialize(
                    error_code,
                    warning_codes)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "ConnectResults")
                    json_data = param_json["ConnectResults"] if "ConnectResults" in param_json else {}
                    self.__initialize(
                        error_code if error_code is not None else ( ConnectResults._default_params["error_code"] if "error_code" in ConnectResults._default_params else ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None)),
                        warning_codes if warning_codes is not None else ( ConnectResults._default_params["warning_codes"] if "warning_codes" in ConnectResults._default_params else [WarningCode(data) for data in (json_data["warningCodes"] if "warningCodes" in json_data else None)]))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None):
        """Set the default values of the ``ConnectResults`` object.

        Parameters
        ----------
        error_code : ErrorCode, optional
            Error Code associated with failure of operation.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the operation.
        """
        args = locals()
        [ConnectResults._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``ConnectResults`` object.

        Examples
        --------
        >>> ConnectResults.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in ConnectResults._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._error_code is not None:
            json_data["errorCode"] = self._error_code
        if self._warning_codes is not None:
            json_data["warningCodes"] = [data for data in self._warning_codes]
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "error_code :  %s\nwarning_codes :  %s" % (self._error_code, '[' + ''.join('\n' + str(data) for data in self._warning_codes) + ']')
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def error_code(self) -> ErrorCode:
        """Error Code associated with failure of operation.
        """
        return self._error_code

    @error_code.setter
    def error_code(self, value: ErrorCode):
        self._error_code = value

    @property
    def warning_codes(self) -> List[WarningCode]:
        """Warning codes associated with the operation.
        """
        return self._warning_codes

    @warning_codes.setter
    def warning_codes(self, value: List[WarningCode]):
        self._warning_codes = value

class IntersectParams(CoreObject):
    """Parameters used for intersection.

    Parameters
    ----------
    model : Model
        Model to create a ``IntersectParams`` object with default parameters.
    tolerance : float, optional
        Intersection tolerance.
    use_absolute_tolerance : bool, optional
        True if tolerance provided is absolute value.
    remesh : bool, optional
        Local remesh at the intersection.
    collapse_feature_angle : float, optional
        Angle to preserve features while performing collapse in improve operation.
    collapse_target_skewness : float, optional
        Perform collapse on faces with skewness above the provided target skewness.
    json_data : dict, optional
        JSON dictionary to create a ``IntersectParams`` object with provided parameters.

    Examples
    --------
    >>> intersect_params = prime.IntersectParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            tolerance : float,
            use_absolute_tolerance : bool,
            remesh : bool,
            collapse_feature_angle : float,
            collapse_target_skewness : float):
        self._tolerance = tolerance
        self._use_absolute_tolerance = use_absolute_tolerance
        self._remesh = remesh
        self._collapse_feature_angle = collapse_feature_angle
        self._collapse_target_skewness = collapse_target_skewness

    def __init__(
            self,
            model: CommunicationManager=None,
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            collapse_feature_angle : float = None,
            collapse_target_skewness : float = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``IntersectParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``IntersectParams`` object with default parameters.
        tolerance : float, optional
            Intersection tolerance.
        use_absolute_tolerance : bool, optional
            True if tolerance provided is absolute value.
        remesh : bool, optional
            Local remesh at the intersection.
        collapse_feature_angle : float, optional
            Angle to preserve features while performing collapse in improve operation.
        collapse_target_skewness : float, optional
            Perform collapse on faces with skewness above the provided target skewness.
        json_data : dict, optional
            JSON dictionary to create a ``IntersectParams`` object with provided parameters.

        Examples
        --------
        >>> intersect_params = prime.IntersectParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["tolerance"] if "tolerance" in json_data else None,
                json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None,
                json_data["remesh"] if "remesh" in json_data else None,
                json_data["collapseFeatureAngle"] if "collapseFeatureAngle" in json_data else None,
                json_data["collapseTargetSkewness"] if "collapseTargetSkewness" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [tolerance, use_absolute_tolerance, remesh, collapse_feature_angle, collapse_target_skewness])
            if all_field_specified:
                self.__initialize(
                    tolerance,
                    use_absolute_tolerance,
                    remesh,
                    collapse_feature_angle,
                    collapse_target_skewness)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "IntersectParams")
                    json_data = param_json["IntersectParams"] if "IntersectParams" in param_json else {}
                    self.__initialize(
                        tolerance if tolerance is not None else ( IntersectParams._default_params["tolerance"] if "tolerance" in IntersectParams._default_params else (json_data["tolerance"] if "tolerance" in json_data else None)),
                        use_absolute_tolerance if use_absolute_tolerance is not None else ( IntersectParams._default_params["use_absolute_tolerance"] if "use_absolute_tolerance" in IntersectParams._default_params else (json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None)),
                        remesh if remesh is not None else ( IntersectParams._default_params["remesh"] if "remesh" in IntersectParams._default_params else (json_data["remesh"] if "remesh" in json_data else None)),
                        collapse_feature_angle if collapse_feature_angle is not None else ( IntersectParams._default_params["collapse_feature_angle"] if "collapse_feature_angle" in IntersectParams._default_params else (json_data["collapseFeatureAngle"] if "collapseFeatureAngle" in json_data else None)),
                        collapse_target_skewness if collapse_target_skewness is not None else ( IntersectParams._default_params["collapse_target_skewness"] if "collapse_target_skewness" in IntersectParams._default_params else (json_data["collapseTargetSkewness"] if "collapseTargetSkewness" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            collapse_feature_angle : float = None,
            collapse_target_skewness : float = None):
        """Set the default values of the ``IntersectParams`` object.

        Parameters
        ----------
        tolerance : float, optional
            Intersection tolerance.
        use_absolute_tolerance : bool, optional
            True if tolerance provided is absolute value.
        remesh : bool, optional
            Local remesh at the intersection.
        collapse_feature_angle : float, optional
            Angle to preserve features while performing collapse in improve operation.
        collapse_target_skewness : float, optional
            Perform collapse on faces with skewness above the provided target skewness.
        """
        args = locals()
        [IntersectParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``IntersectParams`` object.

        Examples
        --------
        >>> IntersectParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in IntersectParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._tolerance is not None:
            json_data["tolerance"] = self._tolerance
        if self._use_absolute_tolerance is not None:
            json_data["useAbsoluteTolerance"] = self._use_absolute_tolerance
        if self._remesh is not None:
            json_data["remesh"] = self._remesh
        if self._collapse_feature_angle is not None:
            json_data["collapseFeatureAngle"] = self._collapse_feature_angle
        if self._collapse_target_skewness is not None:
            json_data["collapseTargetSkewness"] = self._collapse_target_skewness
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "tolerance :  %s\nuse_absolute_tolerance :  %s\nremesh :  %s\ncollapse_feature_angle :  %s\ncollapse_target_skewness :  %s" % (self._tolerance, self._use_absolute_tolerance, self._remesh, self._collapse_feature_angle, self._collapse_target_skewness)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def tolerance(self) -> float:
        """Intersection tolerance.
        """
        return self._tolerance

    @tolerance.setter
    def tolerance(self, value: float):
        self._tolerance = value

    @property
    def use_absolute_tolerance(self) -> bool:
        """True if tolerance provided is absolute value.
        """
        return self._use_absolute_tolerance

    @use_absolute_tolerance.setter
    def use_absolute_tolerance(self, value: bool):
        self._use_absolute_tolerance = value

    @property
    def remesh(self) -> bool:
        """Local remesh at the intersection.
        """
        return self._remesh

    @remesh.setter
    def remesh(self, value: bool):
        self._remesh = value

    @property
    def collapse_feature_angle(self) -> float:
        """Angle to preserve features while performing collapse in improve operation.
        """
        return self._collapse_feature_angle

    @collapse_feature_angle.setter
    def collapse_feature_angle(self, value: float):
        self._collapse_feature_angle = value

    @property
    def collapse_target_skewness(self) -> float:
        """Perform collapse on faces with skewness above the provided target skewness.
        """
        return self._collapse_target_skewness

    @collapse_target_skewness.setter
    def collapse_target_skewness(self, value: float):
        self._collapse_target_skewness = value

class JoinParams(CoreObject):
    """Parameters used for join.

    Parameters
    ----------
    model : Model
        Model to create a ``JoinParams`` object with default parameters.
    tolerance : float, optional
        Overlap tolerance between overlapping zonelets.
    use_absolute_tolerance : bool, optional
        Tolerance provided is absolute value.
    remesh : bool, optional
        Remesh at overlap surface boundary.
    match_angle : float, optional
        Match angle determines face pair inclination for overlap consideration.
    overlap_zone_name : str, optional
        Name of face zone to which the overlap zonelets are assigned.
    json_data : dict, optional
        JSON dictionary to create a ``JoinParams`` object with provided parameters.

    Examples
    --------
    >>> join_params = prime.JoinParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            tolerance : float,
            use_absolute_tolerance : bool,
            remesh : bool,
            match_angle : float,
            overlap_zone_name : str):
        self._tolerance = tolerance
        self._use_absolute_tolerance = use_absolute_tolerance
        self._remesh = remesh
        self._match_angle = match_angle
        self._overlap_zone_name = overlap_zone_name

    def __init__(
            self,
            model: CommunicationManager=None,
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            match_angle : float = None,
            overlap_zone_name : str = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``JoinParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``JoinParams`` object with default parameters.
        tolerance : float, optional
            Overlap tolerance between overlapping zonelets.
        use_absolute_tolerance : bool, optional
            Tolerance provided is absolute value.
        remesh : bool, optional
            Remesh at overlap surface boundary.
        match_angle : float, optional
            Match angle determines face pair inclination for overlap consideration.
        overlap_zone_name : str, optional
            Name of face zone to which the overlap zonelets are assigned.
        json_data : dict, optional
            JSON dictionary to create a ``JoinParams`` object with provided parameters.

        Examples
        --------
        >>> join_params = prime.JoinParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["tolerance"] if "tolerance" in json_data else None,
                json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None,
                json_data["remesh"] if "remesh" in json_data else None,
                json_data["matchAngle"] if "matchAngle" in json_data else None,
                json_data["overlapZoneName"] if "overlapZoneName" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [tolerance, use_absolute_tolerance, remesh, match_angle, overlap_zone_name])
            if all_field_specified:
                self.__initialize(
                    tolerance,
                    use_absolute_tolerance,
                    remesh,
                    match_angle,
                    overlap_zone_name)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "JoinParams")
                    json_data = param_json["JoinParams"] if "JoinParams" in param_json else {}
                    self.__initialize(
                        tolerance if tolerance is not None else ( JoinParams._default_params["tolerance"] if "tolerance" in JoinParams._default_params else (json_data["tolerance"] if "tolerance" in json_data else None)),
                        use_absolute_tolerance if use_absolute_tolerance is not None else ( JoinParams._default_params["use_absolute_tolerance"] if "use_absolute_tolerance" in JoinParams._default_params else (json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None)),
                        remesh if remesh is not None else ( JoinParams._default_params["remesh"] if "remesh" in JoinParams._default_params else (json_data["remesh"] if "remesh" in json_data else None)),
                        match_angle if match_angle is not None else ( JoinParams._default_params["match_angle"] if "match_angle" in JoinParams._default_params else (json_data["matchAngle"] if "matchAngle" in json_data else None)),
                        overlap_zone_name if overlap_zone_name is not None else ( JoinParams._default_params["overlap_zone_name"] if "overlap_zone_name" in JoinParams._default_params else (json_data["overlapZoneName"] if "overlapZoneName" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            match_angle : float = None,
            overlap_zone_name : str = None):
        """Set the default values of the ``JoinParams`` object.

        Parameters
        ----------
        tolerance : float, optional
            Overlap tolerance between overlapping zonelets.
        use_absolute_tolerance : bool, optional
            Tolerance provided is absolute value.
        remesh : bool, optional
            Remesh at overlap surface boundary.
        match_angle : float, optional
            Match angle determines face pair inclination for overlap consideration.
        overlap_zone_name : str, optional
            Name of face zone to which the overlap zonelets are assigned.
        """
        args = locals()
        [JoinParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``JoinParams`` object.

        Examples
        --------
        >>> JoinParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in JoinParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._tolerance is not None:
            json_data["tolerance"] = self._tolerance
        if self._use_absolute_tolerance is not None:
            json_data["useAbsoluteTolerance"] = self._use_absolute_tolerance
        if self._remesh is not None:
            json_data["remesh"] = self._remesh
        if self._match_angle is not None:
            json_data["matchAngle"] = self._match_angle
        if self._overlap_zone_name is not None:
            json_data["overlapZoneName"] = self._overlap_zone_name
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "tolerance :  %s\nuse_absolute_tolerance :  %s\nremesh :  %s\nmatch_angle :  %s\noverlap_zone_name :  %s" % (self._tolerance, self._use_absolute_tolerance, self._remesh, self._match_angle, self._overlap_zone_name)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def tolerance(self) -> float:
        """Overlap tolerance between overlapping zonelets.
        """
        return self._tolerance

    @tolerance.setter
    def tolerance(self, value: float):
        self._tolerance = value

    @property
    def use_absolute_tolerance(self) -> bool:
        """Tolerance provided is absolute value.
        """
        return self._use_absolute_tolerance

    @use_absolute_tolerance.setter
    def use_absolute_tolerance(self, value: bool):
        self._use_absolute_tolerance = value

    @property
    def remesh(self) -> bool:
        """Remesh at overlap surface boundary.
        """
        return self._remesh

    @remesh.setter
    def remesh(self, value: bool):
        self._remesh = value

    @property
    def match_angle(self) -> float:
        """Match angle determines face pair inclination for overlap consideration.
        """
        return self._match_angle

    @match_angle.setter
    def match_angle(self, value: float):
        self._match_angle = value

    @property
    def overlap_zone_name(self) -> str:
        """Name of face zone to which the overlap zonelets are assigned.
        """
        return self._overlap_zone_name

    @overlap_zone_name.setter
    def overlap_zone_name(self, value: str):
        self._overlap_zone_name = value

class SubtractVolumesParams(CoreObject):
    """Parameters to control the volume subtract operation.

    Parameters
    ----------
    model : Model
        Model to create a ``SubtractVolumesParams`` object with default parameters.
    ignore_face_zonelets : Iterable[int], optional
        Face zonelet ids that subtract volumes should not remove (for example, periodic or fluid cap zonelets). If ignore face zonelets are provided, then the target volumes after subtract operation need to be recomputed.
    check_cutters : bool, optional
        Option to manage intersecting cutter volumes. When check cutters is False an error message is provided if multiple cutters intersect. Overlapping cutter volumes are not supported.
    keep_cutters : bool, optional
        Option to retain cutter volumes.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    json_data : dict, optional
        JSON dictionary to create a ``SubtractVolumesParams`` object with provided parameters.

    Examples
    --------
    >>> subtract_volumes_params = prime.SubtractVolumesParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            ignore_face_zonelets : Iterable[int],
            check_cutters : bool,
            keep_cutters : bool):
        self._ignore_face_zonelets = ignore_face_zonelets if isinstance(ignore_face_zonelets, np.ndarray) else np.array(ignore_face_zonelets, dtype=np.int32) if ignore_face_zonelets is not None else None
        self._check_cutters = check_cutters
        self._keep_cutters = keep_cutters

    def __init__(
            self,
            model: CommunicationManager=None,
            ignore_face_zonelets : Iterable[int] = None,
            check_cutters : bool = None,
            keep_cutters : bool = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``SubtractVolumesParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``SubtractVolumesParams`` object with default parameters.
        ignore_face_zonelets : Iterable[int], optional
            Face zonelet ids that subtract volumes should not remove (for example, periodic or fluid cap zonelets). If ignore face zonelets are provided, then the target volumes after subtract operation need to be recomputed.
        check_cutters : bool, optional
            Option to manage intersecting cutter volumes. When check cutters is False an error message is provided if multiple cutters intersect. Overlapping cutter volumes are not supported.
        keep_cutters : bool, optional
            Option to retain cutter volumes.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        json_data : dict, optional
            JSON dictionary to create a ``SubtractVolumesParams`` object with provided parameters.

        Examples
        --------
        >>> subtract_volumes_params = prime.SubtractVolumesParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["ignoreFaceZonelets"] if "ignoreFaceZonelets" in json_data else None,
                json_data["checkCutters"] if "checkCutters" in json_data else None,
                json_data["keepCutters"] if "keepCutters" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [ignore_face_zonelets, check_cutters, keep_cutters])
            if all_field_specified:
                self.__initialize(
                    ignore_face_zonelets,
                    check_cutters,
                    keep_cutters)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "SubtractVolumesParams")
                    json_data = param_json["SubtractVolumesParams"] if "SubtractVolumesParams" in param_json else {}
                    self.__initialize(
                        ignore_face_zonelets if ignore_face_zonelets is not None else ( SubtractVolumesParams._default_params["ignore_face_zonelets"] if "ignore_face_zonelets" in SubtractVolumesParams._default_params else (json_data["ignoreFaceZonelets"] if "ignoreFaceZonelets" in json_data else None)),
                        check_cutters if check_cutters is not None else ( SubtractVolumesParams._default_params["check_cutters"] if "check_cutters" in SubtractVolumesParams._default_params else (json_data["checkCutters"] if "checkCutters" in json_data else None)),
                        keep_cutters if keep_cutters is not None else ( SubtractVolumesParams._default_params["keep_cutters"] if "keep_cutters" in SubtractVolumesParams._default_params else (json_data["keepCutters"] if "keepCutters" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            ignore_face_zonelets : Iterable[int] = None,
            check_cutters : bool = None,
            keep_cutters : bool = None):
        """Set the default values of the ``SubtractVolumesParams`` object.

        Parameters
        ----------
        ignore_face_zonelets : Iterable[int], optional
            Face zonelet ids that subtract volumes should not remove (for example, periodic or fluid cap zonelets). If ignore face zonelets are provided, then the target volumes after subtract operation need to be recomputed.
        check_cutters : bool, optional
            Option to manage intersecting cutter volumes. When check cutters is False an error message is provided if multiple cutters intersect. Overlapping cutter volumes are not supported.
        keep_cutters : bool, optional
            Option to retain cutter volumes.
        """
        args = locals()
        [SubtractVolumesParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``SubtractVolumesParams`` object.

        Examples
        --------
        >>> SubtractVolumesParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in SubtractVolumesParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._ignore_face_zonelets is not None:
            json_data["ignoreFaceZonelets"] = self._ignore_face_zonelets
        if self._check_cutters is not None:
            json_data["checkCutters"] = self._check_cutters
        if self._keep_cutters is not None:
            json_data["keepCutters"] = self._keep_cutters
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "ignore_face_zonelets :  %s\ncheck_cutters :  %s\nkeep_cutters :  %s" % (self._ignore_face_zonelets, self._check_cutters, self._keep_cutters)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def ignore_face_zonelets(self) -> Iterable[int]:
        """Face zonelet ids that subtract volumes should not remove (for example, periodic or fluid cap zonelets). If ignore face zonelets are provided, then the target volumes after subtract operation need to be recomputed.
        """
        return self._ignore_face_zonelets

    @ignore_face_zonelets.setter
    def ignore_face_zonelets(self, value: Iterable[int]):
        self._ignore_face_zonelets = value

    @property
    def check_cutters(self) -> bool:
        """Option to manage intersecting cutter volumes. When check cutters is False an error message is provided if multiple cutters intersect. Overlapping cutter volumes are not supported.
        """
        return self._check_cutters

    @check_cutters.setter
    def check_cutters(self, value: bool):
        self._check_cutters = value

    @property
    def keep_cutters(self) -> bool:
        """Option to retain cutter volumes.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._keep_cutters

    @keep_cutters.setter
    def keep_cutters(self, value: bool):
        self._keep_cutters = value

class SubtractVolumesResults(CoreObject):
    """Results of the volume subtract operation.

    Parameters
    ----------
    model : Model
        Model to create a ``SubtractVolumesResults`` object with default parameters.
    error_code : ErrorCode, optional
        Error code associated with the volume subtract operation.
    warning_codes : List[WarningCode], optional
        Warning codes associated with the volume subtract operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    json_data : dict, optional
        JSON dictionary to create a ``SubtractVolumesResults`` object with provided parameters.

    Examples
    --------
    >>> subtract_volumes_results = prime.SubtractVolumesResults(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            error_code : ErrorCode,
            warning_codes : List[WarningCode]):
        self._error_code = ErrorCode(error_code)
        self._warning_codes = warning_codes

    def __init__(
            self,
            model: CommunicationManager=None,
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``SubtractVolumesResults`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``SubtractVolumesResults`` object with default parameters.
        error_code : ErrorCode, optional
            Error code associated with the volume subtract operation.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the volume subtract operation.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        json_data : dict, optional
            JSON dictionary to create a ``SubtractVolumesResults`` object with provided parameters.

        Examples
        --------
        >>> subtract_volumes_results = prime.SubtractVolumesResults(model = model)
        """
        if json_data:
            self.__initialize(
                ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None),
                [WarningCode(data) for data in json_data["warningCodes"]] if "warningCodes" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [error_code, warning_codes])
            if all_field_specified:
                self.__initialize(
                    error_code,
                    warning_codes)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "SubtractVolumesResults")
                    json_data = param_json["SubtractVolumesResults"] if "SubtractVolumesResults" in param_json else {}
                    self.__initialize(
                        error_code if error_code is not None else ( SubtractVolumesResults._default_params["error_code"] if "error_code" in SubtractVolumesResults._default_params else ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None)),
                        warning_codes if warning_codes is not None else ( SubtractVolumesResults._default_params["warning_codes"] if "warning_codes" in SubtractVolumesResults._default_params else [WarningCode(data) for data in (json_data["warningCodes"] if "warningCodes" in json_data else None)]))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None):
        """Set the default values of the ``SubtractVolumesResults`` object.

        Parameters
        ----------
        error_code : ErrorCode, optional
            Error code associated with the volume subtract operation.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the volume subtract operation.
        """
        args = locals()
        [SubtractVolumesResults._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``SubtractVolumesResults`` object.

        Examples
        --------
        >>> SubtractVolumesResults.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in SubtractVolumesResults._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._error_code is not None:
            json_data["errorCode"] = self._error_code
        if self._warning_codes is not None:
            json_data["warningCodes"] = [data for data in self._warning_codes]
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "error_code :  %s\nwarning_codes :  %s" % (self._error_code, '[' + ''.join('\n' + str(data) for data in self._warning_codes) + ']')
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def error_code(self) -> ErrorCode:
        """Error code associated with the volume subtract operation.
        """
        return self._error_code

    @error_code.setter
    def error_code(self, value: ErrorCode):
        self._error_code = value

    @property
    def warning_codes(self) -> List[WarningCode]:
        """Warning codes associated with the volume subtract operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._warning_codes

    @warning_codes.setter
    def warning_codes(self, value: List[WarningCode]):
        self._warning_codes = value

class StitchParams(CoreObject):
    """Parameters used for stitch operation.

    Parameters
    ----------
    model : Model
        Model to create a ``StitchParams`` object with default parameters.
    tolerance : float, optional
        Distance tolerance for stitching boundaries.
    use_absolute_tolerance : bool, optional
        True if tolerance provided is absolute value.
    remesh : bool, optional
        Remesh at stitch connection.
    enable_multi_threading : bool, optional
        Option to run stitch in parallel using multithread.
    type : StitchType, optional
        Stitch type depending on nature of surface boundary edges to be stitched.
    json_data : dict, optional
        JSON dictionary to create a ``StitchParams`` object with provided parameters.

    Examples
    --------
    >>> stitch_params = prime.StitchParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            tolerance : float,
            use_absolute_tolerance : bool,
            remesh : bool,
            enable_multi_threading : bool,
            type : StitchType):
        self._tolerance = tolerance
        self._use_absolute_tolerance = use_absolute_tolerance
        self._remesh = remesh
        self._enable_multi_threading = enable_multi_threading
        self._type = StitchType(type)

    def __init__(
            self,
            model: CommunicationManager=None,
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            enable_multi_threading : bool = None,
            type : StitchType = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``StitchParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``StitchParams`` object with default parameters.
        tolerance : float, optional
            Distance tolerance for stitching boundaries.
        use_absolute_tolerance : bool, optional
            True if tolerance provided is absolute value.
        remesh : bool, optional
            Remesh at stitch connection.
        enable_multi_threading : bool, optional
            Option to run stitch in parallel using multithread.
        type : StitchType, optional
            Stitch type depending on nature of surface boundary edges to be stitched.
        json_data : dict, optional
            JSON dictionary to create a ``StitchParams`` object with provided parameters.

        Examples
        --------
        >>> stitch_params = prime.StitchParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["tolerance"] if "tolerance" in json_data else None,
                json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None,
                json_data["remesh"] if "remesh" in json_data else None,
                json_data["enableMultiThreading"] if "enableMultiThreading" in json_data else None,
                StitchType(json_data["type"] if "type" in json_data else None))
        else:
            all_field_specified = all(arg is not None for arg in [tolerance, use_absolute_tolerance, remesh, enable_multi_threading, type])
            if all_field_specified:
                self.__initialize(
                    tolerance,
                    use_absolute_tolerance,
                    remesh,
                    enable_multi_threading,
                    type)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "StitchParams")
                    json_data = param_json["StitchParams"] if "StitchParams" in param_json else {}
                    self.__initialize(
                        tolerance if tolerance is not None else ( StitchParams._default_params["tolerance"] if "tolerance" in StitchParams._default_params else (json_data["tolerance"] if "tolerance" in json_data else None)),
                        use_absolute_tolerance if use_absolute_tolerance is not None else ( StitchParams._default_params["use_absolute_tolerance"] if "use_absolute_tolerance" in StitchParams._default_params else (json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None)),
                        remesh if remesh is not None else ( StitchParams._default_params["remesh"] if "remesh" in StitchParams._default_params else (json_data["remesh"] if "remesh" in json_data else None)),
                        enable_multi_threading if enable_multi_threading is not None else ( StitchParams._default_params["enable_multi_threading"] if "enable_multi_threading" in StitchParams._default_params else (json_data["enableMultiThreading"] if "enableMultiThreading" in json_data else None)),
                        type if type is not None else ( StitchParams._default_params["type"] if "type" in StitchParams._default_params else StitchType(json_data["type"] if "type" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            remesh : bool = None,
            enable_multi_threading : bool = None,
            type : StitchType = None):
        """Set the default values of the ``StitchParams`` object.

        Parameters
        ----------
        tolerance : float, optional
            Distance tolerance for stitching boundaries.
        use_absolute_tolerance : bool, optional
            True if tolerance provided is absolute value.
        remesh : bool, optional
            Remesh at stitch connection.
        enable_multi_threading : bool, optional
            Option to run stitch in parallel using multithread.
        type : StitchType, optional
            Stitch type depending on nature of surface boundary edges to be stitched.
        """
        args = locals()
        [StitchParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``StitchParams`` object.

        Examples
        --------
        >>> StitchParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in StitchParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._tolerance is not None:
            json_data["tolerance"] = self._tolerance
        if self._use_absolute_tolerance is not None:
            json_data["useAbsoluteTolerance"] = self._use_absolute_tolerance
        if self._remesh is not None:
            json_data["remesh"] = self._remesh
        if self._enable_multi_threading is not None:
            json_data["enableMultiThreading"] = self._enable_multi_threading
        if self._type is not None:
            json_data["type"] = self._type
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "tolerance :  %s\nuse_absolute_tolerance :  %s\nremesh :  %s\nenable_multi_threading :  %s\ntype :  %s" % (self._tolerance, self._use_absolute_tolerance, self._remesh, self._enable_multi_threading, self._type)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def tolerance(self) -> float:
        """Distance tolerance for stitching boundaries.
        """
        return self._tolerance

    @tolerance.setter
    def tolerance(self, value: float):
        self._tolerance = value

    @property
    def use_absolute_tolerance(self) -> bool:
        """True if tolerance provided is absolute value.
        """
        return self._use_absolute_tolerance

    @use_absolute_tolerance.setter
    def use_absolute_tolerance(self, value: bool):
        self._use_absolute_tolerance = value

    @property
    def remesh(self) -> bool:
        """Remesh at stitch connection.
        """
        return self._remesh

    @remesh.setter
    def remesh(self, value: bool):
        self._remesh = value

    @property
    def enable_multi_threading(self) -> bool:
        """Option to run stitch in parallel using multithread.
        """
        return self._enable_multi_threading

    @enable_multi_threading.setter
    def enable_multi_threading(self, value: bool):
        self._enable_multi_threading = value

    @property
    def type(self) -> StitchType:
        """Stitch type depending on nature of surface boundary edges to be stitched.
        """
        return self._type

    @type.setter
    def type(self, value: StitchType):
        self._type = value

class MergeBoundaryNodesParams(CoreObject):
    """Parameters used for the merge boundary nodes operation.

    Parameters
    ----------
    model : Model
        Model to create a ``MergeBoundaryNodesParams`` object with default parameters.
    tolerance : float, optional
        Distance tolerance for merging boundary nodes.
    use_absolute_tolerance : bool, optional
        Indicates whether the tolerance provided is an absolute value or not.
    merge_node_type : MergeNodeType, optional
        Type of nodes to be merged.
    json_data : dict, optional
        JSON dictionary to create a ``MergeBoundaryNodesParams`` object with provided parameters.

    Examples
    --------
    >>> merge_boundary_nodes_params = prime.MergeBoundaryNodesParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            tolerance : float,
            use_absolute_tolerance : bool,
            merge_node_type : MergeNodeType):
        self._tolerance = tolerance
        self._use_absolute_tolerance = use_absolute_tolerance
        self._merge_node_type = MergeNodeType(merge_node_type)

    def __init__(
            self,
            model: CommunicationManager=None,
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            merge_node_type : MergeNodeType = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``MergeBoundaryNodesParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``MergeBoundaryNodesParams`` object with default parameters.
        tolerance : float, optional
            Distance tolerance for merging boundary nodes.
        use_absolute_tolerance : bool, optional
            Indicates whether the tolerance provided is an absolute value or not.
        merge_node_type : MergeNodeType, optional
            Type of nodes to be merged.
        json_data : dict, optional
            JSON dictionary to create a ``MergeBoundaryNodesParams`` object with provided parameters.

        Examples
        --------
        >>> merge_boundary_nodes_params = prime.MergeBoundaryNodesParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["tolerance"] if "tolerance" in json_data else None,
                json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None,
                MergeNodeType(json_data["mergeNodeType"] if "mergeNodeType" in json_data else None))
        else:
            all_field_specified = all(arg is not None for arg in [tolerance, use_absolute_tolerance, merge_node_type])
            if all_field_specified:
                self.__initialize(
                    tolerance,
                    use_absolute_tolerance,
                    merge_node_type)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "MergeBoundaryNodesParams")
                    json_data = param_json["MergeBoundaryNodesParams"] if "MergeBoundaryNodesParams" in param_json else {}
                    self.__initialize(
                        tolerance if tolerance is not None else ( MergeBoundaryNodesParams._default_params["tolerance"] if "tolerance" in MergeBoundaryNodesParams._default_params else (json_data["tolerance"] if "tolerance" in json_data else None)),
                        use_absolute_tolerance if use_absolute_tolerance is not None else ( MergeBoundaryNodesParams._default_params["use_absolute_tolerance"] if "use_absolute_tolerance" in MergeBoundaryNodesParams._default_params else (json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None)),
                        merge_node_type if merge_node_type is not None else ( MergeBoundaryNodesParams._default_params["merge_node_type"] if "merge_node_type" in MergeBoundaryNodesParams._default_params else MergeNodeType(json_data["mergeNodeType"] if "mergeNodeType" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            tolerance : float = None,
            use_absolute_tolerance : bool = None,
            merge_node_type : MergeNodeType = None):
        """Set the default values of the ``MergeBoundaryNodesParams`` object.

        Parameters
        ----------
        tolerance : float, optional
            Distance tolerance for merging boundary nodes.
        use_absolute_tolerance : bool, optional
            Indicates whether the tolerance provided is an absolute value or not.
        merge_node_type : MergeNodeType, optional
            Type of nodes to be merged.
        """
        args = locals()
        [MergeBoundaryNodesParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``MergeBoundaryNodesParams`` object.

        Examples
        --------
        >>> MergeBoundaryNodesParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in MergeBoundaryNodesParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._tolerance is not None:
            json_data["tolerance"] = self._tolerance
        if self._use_absolute_tolerance is not None:
            json_data["useAbsoluteTolerance"] = self._use_absolute_tolerance
        if self._merge_node_type is not None:
            json_data["mergeNodeType"] = self._merge_node_type
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "tolerance :  %s\nuse_absolute_tolerance :  %s\nmerge_node_type :  %s" % (self._tolerance, self._use_absolute_tolerance, self._merge_node_type)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def tolerance(self) -> float:
        """Distance tolerance for merging boundary nodes.
        """
        return self._tolerance

    @tolerance.setter
    def tolerance(self, value: float):
        self._tolerance = value

    @property
    def use_absolute_tolerance(self) -> bool:
        """Indicates whether the tolerance provided is an absolute value or not.
        """
        return self._use_absolute_tolerance

    @use_absolute_tolerance.setter
    def use_absolute_tolerance(self, value: bool):
        self._use_absolute_tolerance = value

    @property
    def merge_node_type(self) -> MergeNodeType:
        """Type of nodes to be merged.
        """
        return self._merge_node_type

    @merge_node_type.setter
    def merge_node_type(self, value: MergeNodeType):
        self._merge_node_type = value

class MergeBoundaryNodesResults(CoreObject):
    """Results associated with the merge nodes operation.

    Parameters
    ----------
    model : Model
        Model to create a ``MergeBoundaryNodesResults`` object with default parameters.
    error_code : ErrorCode, optional
        Error Code associated with failure of merge nodes operation.
    json_data : dict, optional
        JSON dictionary to create a ``MergeBoundaryNodesResults`` object with provided parameters.

    Examples
    --------
    >>> merge_boundary_nodes_results = prime.MergeBoundaryNodesResults(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            error_code : ErrorCode):
        self._error_code = ErrorCode(error_code)

    def __init__(
            self,
            model: CommunicationManager=None,
            error_code : ErrorCode = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``MergeBoundaryNodesResults`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``MergeBoundaryNodesResults`` object with default parameters.
        error_code : ErrorCode, optional
            Error Code associated with failure of merge nodes operation.
        json_data : dict, optional
            JSON dictionary to create a ``MergeBoundaryNodesResults`` object with provided parameters.

        Examples
        --------
        >>> merge_boundary_nodes_results = prime.MergeBoundaryNodesResults(model = model)
        """
        if json_data:
            self.__initialize(
                ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None))
        else:
            all_field_specified = all(arg is not None for arg in [error_code])
            if all_field_specified:
                self.__initialize(
                    error_code)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "MergeBoundaryNodesResults")
                    json_data = param_json["MergeBoundaryNodesResults"] if "MergeBoundaryNodesResults" in param_json else {}
                    self.__initialize(
                        error_code if error_code is not None else ( MergeBoundaryNodesResults._default_params["error_code"] if "error_code" in MergeBoundaryNodesResults._default_params else ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            error_code : ErrorCode = None):
        """Set the default values of the ``MergeBoundaryNodesResults`` object.

        Parameters
        ----------
        error_code : ErrorCode, optional
            Error Code associated with failure of merge nodes operation.
        """
        args = locals()
        [MergeBoundaryNodesResults._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``MergeBoundaryNodesResults`` object.

        Examples
        --------
        >>> MergeBoundaryNodesResults.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in MergeBoundaryNodesResults._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._error_code is not None:
            json_data["errorCode"] = self._error_code
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "error_code :  %s" % (self._error_code)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def error_code(self) -> ErrorCode:
        """Error Code associated with failure of merge nodes operation.
        """
        return self._error_code

    @error_code.setter
    def error_code(self, value: ErrorCode):
        self._error_code = value

class FuseParams(CoreObject):
    """Parameters for fuse operation.

    Parameters
    ----------
    model : Model
        Model to create a ``FuseParams`` object with default parameters.
    use_absolute_tolerance : bool, optional
        Option to use absolute tolerance value. The default value is false. When use absolute tolerance is true, gap tolerance and side tolerance provided are absolute values.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    gap_tolerance : float, optional
        Gap tolerance between faces to be fused. The default value is 0.05.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    side_tolerance : float, optional
        Side tolerance for fusing to the side edges.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    check_interior : bool, optional
        Option to check the interior nodes. The default value is false. When check interior is true, checks all nodes including boundary edge nodes and nodes inside the faces.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    fuse_option : FuseOption, optional
        Option for treatment of fused surfaces. The default value is None.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    check_orientation : bool, optional
        Option to check the face normal orientation during fuse operation. The default value is true. When check orientation is true, face normal orientation is checked during fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    dump_mesh : bool, optional
        Option to save mesh for debugging. The default value is false. When dump mesh is true, mesh is saved for debugging.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    local_remesh : bool, optional
        Option to remesh the fused region. The default value is true. When local remesh is true, local remeshing of fuse region is performed.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    n_layers : int, optional
        Face layers around region to be fused. The default value is 2.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    separate : bool, optional
        Option to separate fused regions. The default value is false. When separate is true, the fuse regions are separated into different zonelets.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    angle : float, optional
        Faces zonelets with angle less than the provided value are considered for fuse operation. Default value is 45 degrees.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    type : FuseType, optional
        Option to select type of fuse operation. The default value is FuseType_SurfaceOnly which fuses surfaces only.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    json_data : dict, optional
        JSON dictionary to create a ``FuseParams`` object with provided parameters.

    Examples
    --------
    >>> fuse_params = prime.FuseParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            use_absolute_tolerance : bool,
            gap_tolerance : float,
            side_tolerance : float,
            check_interior : bool,
            fuse_option : FuseOption,
            check_orientation : bool,
            dump_mesh : bool,
            local_remesh : bool,
            n_layers : int,
            separate : bool,
            angle : float,
            type : FuseType):
        self._use_absolute_tolerance = use_absolute_tolerance
        self._gap_tolerance = gap_tolerance
        self._side_tolerance = side_tolerance
        self._check_interior = check_interior
        self._fuse_option = FuseOption(fuse_option)
        self._check_orientation = check_orientation
        self._dump_mesh = dump_mesh
        self._local_remesh = local_remesh
        self._n_layers = n_layers
        self._separate = separate
        self._angle = angle
        self._type = FuseType(type)

    def __init__(
            self,
            model: CommunicationManager=None,
            use_absolute_tolerance : bool = None,
            gap_tolerance : float = None,
            side_tolerance : float = None,
            check_interior : bool = None,
            fuse_option : FuseOption = None,
            check_orientation : bool = None,
            dump_mesh : bool = None,
            local_remesh : bool = None,
            n_layers : int = None,
            separate : bool = None,
            angle : float = None,
            type : FuseType = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``FuseParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``FuseParams`` object with default parameters.
        use_absolute_tolerance : bool, optional
            Option to use absolute tolerance value. The default value is false. When use absolute tolerance is true, gap tolerance and side tolerance provided are absolute values.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        gap_tolerance : float, optional
            Gap tolerance between faces to be fused. The default value is 0.05.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        side_tolerance : float, optional
            Side tolerance for fusing to the side edges.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        check_interior : bool, optional
            Option to check the interior nodes. The default value is false. When check interior is true, checks all nodes including boundary edge nodes and nodes inside the faces.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        fuse_option : FuseOption, optional
            Option for treatment of fused surfaces. The default value is None.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        check_orientation : bool, optional
            Option to check the face normal orientation during fuse operation. The default value is true. When check orientation is true, face normal orientation is checked during fuse operation.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        dump_mesh : bool, optional
            Option to save mesh for debugging. The default value is false. When dump mesh is true, mesh is saved for debugging.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        local_remesh : bool, optional
            Option to remesh the fused region. The default value is true. When local remesh is true, local remeshing of fuse region is performed.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        n_layers : int, optional
            Face layers around region to be fused. The default value is 2.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        separate : bool, optional
            Option to separate fused regions. The default value is false. When separate is true, the fuse regions are separated into different zonelets.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        angle : float, optional
            Faces zonelets with angle less than the provided value are considered for fuse operation. Default value is 45 degrees.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        type : FuseType, optional
            Option to select type of fuse operation. The default value is FuseType_SurfaceOnly which fuses surfaces only.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        json_data : dict, optional
            JSON dictionary to create a ``FuseParams`` object with provided parameters.

        Examples
        --------
        >>> fuse_params = prime.FuseParams(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None,
                json_data["gapTolerance"] if "gapTolerance" in json_data else None,
                json_data["sideTolerance"] if "sideTolerance" in json_data else None,
                json_data["checkInterior"] if "checkInterior" in json_data else None,
                FuseOption(json_data["fuseOption"] if "fuseOption" in json_data else None),
                json_data["checkOrientation"] if "checkOrientation" in json_data else None,
                json_data["dumpMesh"] if "dumpMesh" in json_data else None,
                json_data["localRemesh"] if "localRemesh" in json_data else None,
                json_data["nLayers"] if "nLayers" in json_data else None,
                json_data["separate"] if "separate" in json_data else None,
                json_data["angle"] if "angle" in json_data else None,
                FuseType(json_data["type"] if "type" in json_data else None))
        else:
            all_field_specified = all(arg is not None for arg in [use_absolute_tolerance, gap_tolerance, side_tolerance, check_interior, fuse_option, check_orientation, dump_mesh, local_remesh, n_layers, separate, angle, type])
            if all_field_specified:
                self.__initialize(
                    use_absolute_tolerance,
                    gap_tolerance,
                    side_tolerance,
                    check_interior,
                    fuse_option,
                    check_orientation,
                    dump_mesh,
                    local_remesh,
                    n_layers,
                    separate,
                    angle,
                    type)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "FuseParams")
                    json_data = param_json["FuseParams"] if "FuseParams" in param_json else {}
                    self.__initialize(
                        use_absolute_tolerance if use_absolute_tolerance is not None else ( FuseParams._default_params["use_absolute_tolerance"] if "use_absolute_tolerance" in FuseParams._default_params else (json_data["useAbsoluteTolerance"] if "useAbsoluteTolerance" in json_data else None)),
                        gap_tolerance if gap_tolerance is not None else ( FuseParams._default_params["gap_tolerance"] if "gap_tolerance" in FuseParams._default_params else (json_data["gapTolerance"] if "gapTolerance" in json_data else None)),
                        side_tolerance if side_tolerance is not None else ( FuseParams._default_params["side_tolerance"] if "side_tolerance" in FuseParams._default_params else (json_data["sideTolerance"] if "sideTolerance" in json_data else None)),
                        check_interior if check_interior is not None else ( FuseParams._default_params["check_interior"] if "check_interior" in FuseParams._default_params else (json_data["checkInterior"] if "checkInterior" in json_data else None)),
                        fuse_option if fuse_option is not None else ( FuseParams._default_params["fuse_option"] if "fuse_option" in FuseParams._default_params else FuseOption(json_data["fuseOption"] if "fuseOption" in json_data else None)),
                        check_orientation if check_orientation is not None else ( FuseParams._default_params["check_orientation"] if "check_orientation" in FuseParams._default_params else (json_data["checkOrientation"] if "checkOrientation" in json_data else None)),
                        dump_mesh if dump_mesh is not None else ( FuseParams._default_params["dump_mesh"] if "dump_mesh" in FuseParams._default_params else (json_data["dumpMesh"] if "dumpMesh" in json_data else None)),
                        local_remesh if local_remesh is not None else ( FuseParams._default_params["local_remesh"] if "local_remesh" in FuseParams._default_params else (json_data["localRemesh"] if "localRemesh" in json_data else None)),
                        n_layers if n_layers is not None else ( FuseParams._default_params["n_layers"] if "n_layers" in FuseParams._default_params else (json_data["nLayers"] if "nLayers" in json_data else None)),
                        separate if separate is not None else ( FuseParams._default_params["separate"] if "separate" in FuseParams._default_params else (json_data["separate"] if "separate" in json_data else None)),
                        angle if angle is not None else ( FuseParams._default_params["angle"] if "angle" in FuseParams._default_params else (json_data["angle"] if "angle" in json_data else None)),
                        type if type is not None else ( FuseParams._default_params["type"] if "type" in FuseParams._default_params else FuseType(json_data["type"] if "type" in json_data else None)))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            use_absolute_tolerance : bool = None,
            gap_tolerance : float = None,
            side_tolerance : float = None,
            check_interior : bool = None,
            fuse_option : FuseOption = None,
            check_orientation : bool = None,
            dump_mesh : bool = None,
            local_remesh : bool = None,
            n_layers : int = None,
            separate : bool = None,
            angle : float = None,
            type : FuseType = None):
        """Set the default values of the ``FuseParams`` object.

        Parameters
        ----------
        use_absolute_tolerance : bool, optional
            Option to use absolute tolerance value. The default value is false. When use absolute tolerance is true, gap tolerance and side tolerance provided are absolute values.
        gap_tolerance : float, optional
            Gap tolerance between faces to be fused. The default value is 0.05.
        side_tolerance : float, optional
            Side tolerance for fusing to the side edges.
        check_interior : bool, optional
            Option to check the interior nodes. The default value is false. When check interior is true, checks all nodes including boundary edge nodes and nodes inside the faces.
        fuse_option : FuseOption, optional
            Option for treatment of fused surfaces. The default value is None.
        check_orientation : bool, optional
            Option to check the face normal orientation during fuse operation. The default value is true. When check orientation is true, face normal orientation is checked during fuse operation.
        dump_mesh : bool, optional
            Option to save mesh for debugging. The default value is false. When dump mesh is true, mesh is saved for debugging.
        local_remesh : bool, optional
            Option to remesh the fused region. The default value is true. When local remesh is true, local remeshing of fuse region is performed.
        n_layers : int, optional
            Face layers around region to be fused. The default value is 2.
        separate : bool, optional
            Option to separate fused regions. The default value is false. When separate is true, the fuse regions are separated into different zonelets.
        angle : float, optional
            Faces zonelets with angle less than the provided value are considered for fuse operation. Default value is 45 degrees.
        type : FuseType, optional
            Option to select type of fuse operation. The default value is FuseType_SurfaceOnly which fuses surfaces only.
        """
        args = locals()
        [FuseParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``FuseParams`` object.

        Examples
        --------
        >>> FuseParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in FuseParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._use_absolute_tolerance is not None:
            json_data["useAbsoluteTolerance"] = self._use_absolute_tolerance
        if self._gap_tolerance is not None:
            json_data["gapTolerance"] = self._gap_tolerance
        if self._side_tolerance is not None:
            json_data["sideTolerance"] = self._side_tolerance
        if self._check_interior is not None:
            json_data["checkInterior"] = self._check_interior
        if self._fuse_option is not None:
            json_data["fuseOption"] = self._fuse_option
        if self._check_orientation is not None:
            json_data["checkOrientation"] = self._check_orientation
        if self._dump_mesh is not None:
            json_data["dumpMesh"] = self._dump_mesh
        if self._local_remesh is not None:
            json_data["localRemesh"] = self._local_remesh
        if self._n_layers is not None:
            json_data["nLayers"] = self._n_layers
        if self._separate is not None:
            json_data["separate"] = self._separate
        if self._angle is not None:
            json_data["angle"] = self._angle
        if self._type is not None:
            json_data["type"] = self._type
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "use_absolute_tolerance :  %s\ngap_tolerance :  %s\nside_tolerance :  %s\ncheck_interior :  %s\nfuse_option :  %s\ncheck_orientation :  %s\ndump_mesh :  %s\nlocal_remesh :  %s\nn_layers :  %s\nseparate :  %s\nangle :  %s\ntype :  %s" % (self._use_absolute_tolerance, self._gap_tolerance, self._side_tolerance, self._check_interior, self._fuse_option, self._check_orientation, self._dump_mesh, self._local_remesh, self._n_layers, self._separate, self._angle, self._type)
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def use_absolute_tolerance(self) -> bool:
        """Option to use absolute tolerance value. The default value is false. When use absolute tolerance is true, gap tolerance and side tolerance provided are absolute values.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._use_absolute_tolerance

    @use_absolute_tolerance.setter
    def use_absolute_tolerance(self, value: bool):
        self._use_absolute_tolerance = value

    @property
    def gap_tolerance(self) -> float:
        """Gap tolerance between faces to be fused. The default value is 0.05.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._gap_tolerance

    @gap_tolerance.setter
    def gap_tolerance(self, value: float):
        self._gap_tolerance = value

    @property
    def side_tolerance(self) -> float:
        """Side tolerance for fusing to the side edges.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._side_tolerance

    @side_tolerance.setter
    def side_tolerance(self, value: float):
        self._side_tolerance = value

    @property
    def check_interior(self) -> bool:
        """Option to check the interior nodes. The default value is false. When check interior is true, checks all nodes including boundary edge nodes and nodes inside the faces.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._check_interior

    @check_interior.setter
    def check_interior(self, value: bool):
        self._check_interior = value

    @property
    def fuse_option(self) -> FuseOption:
        """Option for treatment of fused surfaces. The default value is None.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._fuse_option

    @fuse_option.setter
    def fuse_option(self, value: FuseOption):
        self._fuse_option = value

    @property
    def check_orientation(self) -> bool:
        """Option to check the face normal orientation during fuse operation. The default value is true. When check orientation is true, face normal orientation is checked during fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._check_orientation

    @check_orientation.setter
    def check_orientation(self, value: bool):
        self._check_orientation = value

    @property
    def dump_mesh(self) -> bool:
        """Option to save mesh for debugging. The default value is false. When dump mesh is true, mesh is saved for debugging.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._dump_mesh

    @dump_mesh.setter
    def dump_mesh(self, value: bool):
        self._dump_mesh = value

    @property
    def local_remesh(self) -> bool:
        """Option to remesh the fused region. The default value is true. When local remesh is true, local remeshing of fuse region is performed.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._local_remesh

    @local_remesh.setter
    def local_remesh(self, value: bool):
        self._local_remesh = value

    @property
    def n_layers(self) -> int:
        """Face layers around region to be fused. The default value is 2.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._n_layers

    @n_layers.setter
    def n_layers(self, value: int):
        self._n_layers = value

    @property
    def separate(self) -> bool:
        """Option to separate fused regions. The default value is false. When separate is true, the fuse regions are separated into different zonelets.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._separate

    @separate.setter
    def separate(self, value: bool):
        self._separate = value

    @property
    def angle(self) -> float:
        """Faces zonelets with angle less than the provided value are considered for fuse operation. Default value is 45 degrees.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._angle

    @angle.setter
    def angle(self, value: float):
        self._angle = value

    @property
    def type(self) -> FuseType:
        """Option to select type of fuse operation. The default value is FuseType_SurfaceOnly which fuses surfaces only.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._type

    @type.setter
    def type(self, value: FuseType):
        self._type = value

class FuseResults(CoreObject):
    """Results associated with the fuse operations.

    Parameters
    ----------
    model : Model
        Model to create a ``FuseResults`` object with default parameters.
    fused_pairs : int, optional
        Number of face region pairs that were fused.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    fused_area : float, optional
        Total area of fused regions from both source and target faces.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    error_code : ErrorCode, optional
        Error code associated with failure of the fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    warning_codes : List[WarningCode], optional
        Warning codes associated with the fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    intersecting_locations : Iterable[float], optional
        Locations where the fuse operation did not remove self-intersections in the input. Each location corresponds to a patch of faces where self-intersections exist. The number of elements in intersecting locations are in multiples of three. For example, zero, three, six, nine, and so on. Each triplet corresponds to coordinates in x, y, and z. For example, if the intersecting locations contain (a, b, c, d, e, f), then (a, b, c) represent the first location and (d, e, f) represent the second location.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    intersecting_zonelet_pairs : List[OverlapPairs], optional
        Contains pairs of face zonelet ids where the fuse operation failed to remove self-intersections in the input.

        **This is a beta parameter**. **The behavior and name may change in the future**.
    json_data : dict, optional
        JSON dictionary to create a ``FuseResults`` object with provided parameters.

    Examples
    --------
    >>> fuse_results = prime.FuseResults(model = model)
    """
    _default_params = {}

    def __initialize(
            self,
            fused_pairs : int,
            fused_area : float,
            error_code : ErrorCode,
            warning_codes : List[WarningCode],
            intersecting_locations : Iterable[float],
            intersecting_zonelet_pairs : List[OverlapPairs]):
        self._fused_pairs = fused_pairs
        self._fused_area = fused_area
        self._error_code = ErrorCode(error_code)
        self._warning_codes = warning_codes
        self._intersecting_locations = intersecting_locations if isinstance(intersecting_locations, np.ndarray) else np.array(intersecting_locations, dtype=np.double) if intersecting_locations is not None else None
        self._intersecting_zonelet_pairs = intersecting_zonelet_pairs

    def __init__(
            self,
            model: CommunicationManager=None,
            fused_pairs : int = None,
            fused_area : float = None,
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None,
            intersecting_locations : Iterable[float] = None,
            intersecting_zonelet_pairs : List[OverlapPairs] = None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``FuseResults`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``FuseResults`` object with default parameters.
        fused_pairs : int, optional
            Number of face region pairs that were fused.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        fused_area : float, optional
            Total area of fused regions from both source and target faces.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        error_code : ErrorCode, optional
            Error code associated with failure of the fuse operation.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the fuse operation.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        intersecting_locations : Iterable[float], optional
            Locations where the fuse operation did not remove self-intersections in the input. Each location corresponds to a patch of faces where self-intersections exist. The number of elements in intersecting locations are in multiples of three. For example, zero, three, six, nine, and so on. Each triplet corresponds to coordinates in x, y, and z. For example, if the intersecting locations contain (a, b, c, d, e, f), then (a, b, c) represent the first location and (d, e, f) represent the second location.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        intersecting_zonelet_pairs : List[OverlapPairs], optional
            Contains pairs of face zonelet ids where the fuse operation failed to remove self-intersections in the input.

            **This is a beta parameter**. **The behavior and name may change in the future**.
        json_data : dict, optional
            JSON dictionary to create a ``FuseResults`` object with provided parameters.

        Examples
        --------
        >>> fuse_results = prime.FuseResults(model = model)
        """
        if json_data:
            self.__initialize(
                json_data["fusedPairs"] if "fusedPairs" in json_data else None,
                json_data["fusedArea"] if "fusedArea" in json_data else None,
                ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None),
                [WarningCode(data) for data in json_data["warningCodes"]] if "warningCodes" in json_data else None,
                json_data["intersectingLocations"] if "intersectingLocations" in json_data else None,
                [OverlapPairs(model = model, json_data = data) for data in json_data["intersectingZoneletPairs"]] if "intersectingZoneletPairs" in json_data else None)
        else:
            all_field_specified = all(arg is not None for arg in [fused_pairs, fused_area, error_code, warning_codes, intersecting_locations, intersecting_zonelet_pairs])
            if all_field_specified:
                self.__initialize(
                    fused_pairs,
                    fused_area,
                    error_code,
                    warning_codes,
                    intersecting_locations,
                    intersecting_zonelet_pairs)
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "FuseResults")
                    json_data = param_json["FuseResults"] if "FuseResults" in param_json else {}
                    self.__initialize(
                        fused_pairs if fused_pairs is not None else ( FuseResults._default_params["fused_pairs"] if "fused_pairs" in FuseResults._default_params else (json_data["fusedPairs"] if "fusedPairs" in json_data else None)),
                        fused_area if fused_area is not None else ( FuseResults._default_params["fused_area"] if "fused_area" in FuseResults._default_params else (json_data["fusedArea"] if "fusedArea" in json_data else None)),
                        error_code if error_code is not None else ( FuseResults._default_params["error_code"] if "error_code" in FuseResults._default_params else ErrorCode(json_data["errorCode"] if "errorCode" in json_data else None)),
                        warning_codes if warning_codes is not None else ( FuseResults._default_params["warning_codes"] if "warning_codes" in FuseResults._default_params else [WarningCode(data) for data in (json_data["warningCodes"] if "warningCodes" in json_data else None)]),
                        intersecting_locations if intersecting_locations is not None else ( FuseResults._default_params["intersecting_locations"] if "intersecting_locations" in FuseResults._default_params else (json_data["intersectingLocations"] if "intersectingLocations" in json_data else None)),
                        intersecting_zonelet_pairs if intersecting_zonelet_pairs is not None else ( FuseResults._default_params["intersecting_zonelet_pairs"] if "intersecting_zonelet_pairs" in FuseResults._default_params else [OverlapPairs(model = model, json_data = data) for data in (json_data["intersectingZoneletPairs"] if "intersectingZoneletPairs" in json_data else None)]))
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default(
            fused_pairs : int = None,
            fused_area : float = None,
            error_code : ErrorCode = None,
            warning_codes : List[WarningCode] = None,
            intersecting_locations : Iterable[float] = None,
            intersecting_zonelet_pairs : List[OverlapPairs] = None):
        """Set the default values of the ``FuseResults`` object.

        Parameters
        ----------
        fused_pairs : int, optional
            Number of face region pairs that were fused.
        fused_area : float, optional
            Total area of fused regions from both source and target faces.
        error_code : ErrorCode, optional
            Error code associated with failure of the fuse operation.
        warning_codes : List[WarningCode], optional
            Warning codes associated with the fuse operation.
        intersecting_locations : Iterable[float], optional
            Locations where the fuse operation did not remove self-intersections in the input. Each location corresponds to a patch of faces where self-intersections exist. The number of elements in intersecting locations are in multiples of three. For example, zero, three, six, nine, and so on. Each triplet corresponds to coordinates in x, y, and z. For example, if the intersecting locations contain (a, b, c, d, e, f), then (a, b, c) represent the first location and (d, e, f) represent the second location.
        intersecting_zonelet_pairs : List[OverlapPairs], optional
            Contains pairs of face zonelet ids where the fuse operation failed to remove self-intersections in the input.
        """
        args = locals()
        [FuseResults._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``FuseResults`` object.

        Examples
        --------
        >>> FuseResults.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in FuseResults._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        if self._fused_pairs is not None:
            json_data["fusedPairs"] = self._fused_pairs
        if self._fused_area is not None:
            json_data["fusedArea"] = self._fused_area
        if self._error_code is not None:
            json_data["errorCode"] = self._error_code
        if self._warning_codes is not None:
            json_data["warningCodes"] = [data for data in self._warning_codes]
        if self._intersecting_locations is not None:
            json_data["intersectingLocations"] = self._intersecting_locations
        if self._intersecting_zonelet_pairs is not None:
            json_data["intersectingZoneletPairs"] = [data._jsonify() for data in self._intersecting_zonelet_pairs]
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "fused_pairs :  %s\nfused_area :  %s\nerror_code :  %s\nwarning_codes :  %s\nintersecting_locations :  %s\nintersecting_zonelet_pairs :  %s" % (self._fused_pairs, self._fused_area, self._error_code, '[' + ''.join('\n' + str(data) for data in self._warning_codes) + ']', self._intersecting_locations, '[' + ''.join('\n' + str(data) for data in self._intersecting_zonelet_pairs) + ']')
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        return message

    @property
    def fused_pairs(self) -> int:
        """Number of face region pairs that were fused.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._fused_pairs

    @fused_pairs.setter
    def fused_pairs(self, value: int):
        self._fused_pairs = value

    @property
    def fused_area(self) -> float:
        """Total area of fused regions from both source and target faces.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._fused_area

    @fused_area.setter
    def fused_area(self, value: float):
        self._fused_area = value

    @property
    def error_code(self) -> ErrorCode:
        """Error code associated with failure of the fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._error_code

    @error_code.setter
    def error_code(self, value: ErrorCode):
        self._error_code = value

    @property
    def warning_codes(self) -> List[WarningCode]:
        """Warning codes associated with the fuse operation.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._warning_codes

    @warning_codes.setter
    def warning_codes(self, value: List[WarningCode]):
        self._warning_codes = value

    @property
    def intersecting_locations(self) -> Iterable[float]:
        """Locations where the fuse operation did not remove self-intersections in the input. Each location corresponds to a patch of faces where self-intersections exist. The number of elements in intersecting locations are in multiples of three. For example, zero, three, six, nine, and so on. Each triplet corresponds to coordinates in x, y, and z. For example, if the intersecting locations contain (a, b, c, d, e, f), then (a, b, c) represent the first location and (d, e, f) represent the second location.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._intersecting_locations

    @intersecting_locations.setter
    def intersecting_locations(self, value: Iterable[float]):
        self._intersecting_locations = value

    @property
    def intersecting_zonelet_pairs(self) -> List[OverlapPairs]:
        """Contains pairs of face zonelet ids where the fuse operation failed to remove self-intersections in the input.

        **This is a beta parameter**. **The behavior and name may change in the future**.
        """
        return self._intersecting_zonelet_pairs

    @intersecting_zonelet_pairs.setter
    def intersecting_zonelet_pairs(self, value: List[OverlapPairs]):
        self._intersecting_zonelet_pairs = value

class ConnectCapsParams(CoreObject):
    """Parameters for cap connection operation.

    Parameters
    ----------
    model : Model
        Model to create a ``ConnectCapsParams`` object with default parameters.
    json_data : dict, optional
        JSON dictionary to create a ``ConnectCapsParams`` object with provided parameters.

    Notes
    -----
    **This is a beta class**. **The behavior and implementation may change in future**.

    Examples
    --------
    >>> connect_caps_params = prime.ConnectCapsParams(model = model)
    """
    _default_params = {}

    def __initialize(
            self):
        pass

    def __init__(
            self,
            model: CommunicationManager=None,
            json_data : dict = None,
             **kwargs):
        """Initialize a ``ConnectCapsParams`` object.

        Parameters
        ----------
        model : Model
            Model to create a ``ConnectCapsParams`` object with default parameters.
        json_data : dict, optional
            JSON dictionary to create a ``ConnectCapsParams`` object with provided parameters.

        Examples
        --------
        >>> connect_caps_params = prime.ConnectCapsParams(model = model)
        """
        if json_data:
            self.__initialize()
        else:
            all_field_specified = all(arg is not None for arg in [])
            if all_field_specified:
                self.__initialize()
            else:
                if model is None:
                    raise ValueError("Invalid assignment. Either pass a model or specify all properties.")
                else:
                    param_json = model._communicator.initialize_params(model, "ConnectCapsParams")
                    json_data = param_json["ConnectCapsParams"] if "ConnectCapsParams" in param_json else {}
                    self.__initialize()
        self._custom_params = kwargs
        if model is not None:
            [ model._logger.debug(f'Unsupported argument : {key}') for key in kwargs ]
        [setattr(type(self), key, property(lambda self, key = key:  self._custom_params[key] if key in self._custom_params else None,
        lambda self, value, key = key : self._custom_params.update({ key: value }))) for key in kwargs]
        self._freeze()

    @staticmethod
    def set_default():
        """Set the default values of the ``ConnectCapsParams`` object.

        """
        args = locals()
        [ConnectCapsParams._default_params.update({ key: value }) for key, value in args.items() if value is not None]

    @staticmethod
    def print_default():
        """Print the default values of ``ConnectCapsParams`` object.

        Examples
        --------
        >>> ConnectCapsParams.print_default()
        """
        message = ""
        message += ''.join(str(key) + ' : ' + str(value) + '\n' for key, value in ConnectCapsParams._default_params.items())
        print(message)

    def _jsonify(self) -> Dict[str, Any]:
        json_data = {}
        [ json_data.update({ utils.to_camel_case(key) : value }) for key, value in self._custom_params.items()]
        return json_data

    def __str__(self) -> str:
        message = "" % ()
        message += ''.join('\n' + str(key) + ' : ' + str(value) for key, value in self._custom_params.items())
        if len(message) == 0:
            message = 'The object has no parameters to print.'
        return message
