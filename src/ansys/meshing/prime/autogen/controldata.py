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
from __future__ import annotations
from ansys.meshing.prime.internals.comm_manager import CommunicationManager
from ansys.meshing.prime.params.primestructs import *
from ansys.meshing.prime.autogen.coreobject import *
from typing import Dict, Any, Union, List, Iterable

class ControlData(CoreObject):
    """ControlData has all controls like size controls, prism controls, wrapper controls and more.

    Parameters
    ----------
    model : Model
        Server model to create ControlData object.
    id : int
        Id of the ControlData.
    object_id : int
        Object id of the ControlData.
    name : str
        Name of the ControlData.
    """

    def __init__(self, model: CommunicationManager, id: int, object_id: int, name: str):
        """ Initialize ControlData """
        self._model = model
        self._comm = model._communicator
        self._id = id
        self._object_id = object_id
        self._name = name
        self._freeze()

    def create_wrapper_control(self) -> List[Any]:
        """ Creates wrapper control with defaults.


        Returns
        -------
        WrapperControl
            Returns the wrapper control.

        Notes
        -----
        A wrapper control with defaults is created on calling this API.

        Examples
        --------
        >>> wrapper_control = model.control_data.create_wrapper_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreateWrapperControl"
        self._model._print_logs_before_command("create_wrapper_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_wrapper_control")
        return result

    def create_multi_zone_control(self) -> List[Any]:
        """ Creates MultiZone control with defaults.


        Returns
        -------
        MultiZoneControl
            Returns the MultiZone control.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> multizone_control = model.control_data.create_multizone_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreateMultiZoneControl"
        self._model._print_beta_api_warning("create_multi_zone_control")
        self._model._print_logs_before_command("create_multi_zone_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_multi_zone_control")
        return result

    def get_wrapper_control_by_name(self, name : str) -> List[Any]:
        """ Gets the wrapper control for the given name.


        Parameters
        ----------
        name : str
            Wrapper control name.

        Returns
        -------
        WrapperControl
            Returns the wrapper control object based on the name.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> wrapper_control = control_data.get_wrapper_control_by_name(name)

        """
        if not isinstance(name, str):
            raise TypeError("Invalid argument type passed for 'name'. Valid argument type is str.")
        args = {"name" : name}
        command_name = "PrimeMesh::ControlData/GetWrapperControlByName"
        self._model._print_beta_api_warning("get_wrapper_control_by_name")
        self._model._print_logs_before_command("get_wrapper_control_by_name", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_wrapper_control_by_name")
        return result

    def get_multi_zone_controls(self) -> Iterable[int]:
        """ Gets ids of all the MultiZone controls.


        Returns
        -------
        Iterable[int]
            Returns all the MultiZone control ids.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> multizone_controls = model.control_data.get_multi_zone_controls()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/GetMultiZoneControls"
        self._model._print_beta_api_warning("get_multi_zone_controls")
        self._model._print_logs_before_command("get_multi_zone_controls", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_multi_zone_controls")
        return result

    def create_size_control(self, sizing_type : SizingType) -> List[Any]:
        """ Creates size control for the given sizing type.


        Parameters
        ----------
        sizing_type : SizingType
            Sizing type used to create a size control.

            **This is a beta parameter**. **The behavior and name may change in the future**.

        Returns
        -------
        SizeControl
            Returns the size control.

        Notes
        -----
        An empty size control is created on calling this API.

        Examples
        --------
        >>> size_control = model.control_data.create_size_control(SizingType.CURVATURE)

        """
        if type(sizing_type).__name__ != 'SizingType':
            raise TypeError("Invalid argument type passed for 'sizing_type'. Valid argument type is SizingType.")
        args = {"sizing_type" : sizing_type}
        command_name = "PrimeMesh::ControlData/CreateSizeControl"
        self._model._print_logs_before_command("create_size_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_size_control")
        self._model._update_size_controls()
        return result

    def get_size_control_by_name(self, name : str) -> List[Any]:
        """ Gets the SizeControl with the given name.


        Parameters
        ----------
        name : str
            Name of the SizeControl.

        Returns
        -------
        SizeControl
            Returns a pointer to the given SizeControl name.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> size_control = control_data.get_size_control_by_name(name)

        """
        if not isinstance(name, str):
            raise TypeError("Invalid argument type passed for 'name'. Valid argument type is str.")
        args = {"name" : name}
        command_name = "PrimeMesh::ControlData/GetSizeControlByName"
        self._model._print_beta_api_warning("get_size_control_by_name")
        self._model._print_logs_before_command("get_size_control_by_name", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_size_control_by_name")
        return result

    def create_prism_control(self) -> List[Any]:
        """ Creates the PrismControl.


        Returns
        -------
        PrismControl
            Returns the PrismControl.


        Examples
        --------
        >>> prism_control = model.control_data.create_prism_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreatePrismControl"
        self._model._print_logs_before_command("create_prism_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_prism_control")
        return result

    def create_shell_bl_control(self) -> List[Any]:
        """ Creates the ShellBLControl.


        Returns
        -------
        ShellBLControl
            Returns the ShellBLControl.


        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> shell_bl_control = model.control_data.create_shell_bl_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreateShellBLControl"
        self._model._print_beta_api_warning("create_shell_bl_control")
        self._model._print_logs_before_command("create_shell_bl_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_shell_bl_control")
        return result

    def create_thin_volume_control(self) -> List[Any]:
        """ Creates the ThinVolumeControl.


        Returns
        -------
        ThinVolumeControl
            Returns the ThinVolumeControl.


        Examples
        --------
        >>> thin_volume_control = model.control_data.create_thin_volume_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreateThinVolumeControl"
        self._model._print_logs_before_command("create_thin_volume_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_thin_volume_control")
        return result

    def get_prism_control_by_name(self, name : str) -> List[Any]:
        """ Gets the PrismControl with the given name.


        Parameters
        ----------
        name : str
            Name of the PrismControl.

        Returns
        -------
        PrismControl
            Returns a pointer to the PrismControl with the given name.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> prism_control = control_data.get_prism_control_by_name(name)

        """
        if not isinstance(name, str):
            raise TypeError("Invalid argument type passed for 'name'. Valid argument type is str.")
        args = {"name" : name}
        command_name = "PrimeMesh::ControlData/GetPrismControlByName"
        self._model._print_beta_api_warning("get_prism_control_by_name")
        self._model._print_logs_before_command("get_prism_control_by_name", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_prism_control_by_name")
        return result

    def create_volume_control(self) -> List[Any]:
        """ Creates the volume control.


        Returns
        -------
        VolumeControl
            Returns the volume control.

        Examples
        --------
        >>> volume_control = model.control_data.create_volume_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreateVolumeControl"
        self._model._print_logs_before_command("create_volume_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_volume_control")
        return result

    def get_volume_control_by_name(self, name : str) -> List[Any]:
        """ Gets the VolumeControl with the given name.


        Parameters
        ----------
        name : str
            Name of the VolumeControl.

        Returns
        -------
        VolumeControl
            Returns a pointer to the VolumeControl with the given name.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> volume_control = control_data.get_volume_control_by_name(name)

        """
        if not isinstance(name, str):
            raise TypeError("Invalid argument type passed for 'name'. Valid argument type is str.")
        args = {"name" : name}
        command_name = "PrimeMesh::ControlData/GetVolumeControlByName"
        self._model._print_beta_api_warning("get_volume_control_by_name")
        self._model._print_logs_before_command("get_volume_control_by_name", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_volume_control_by_name")
        return result

    def create_periodic_control(self) -> List[Any]:
        """ Creates the periodic control.


        Returns
        -------
        PeriodicControl
            Returns the periodic control.

        Examples
        --------
        >>> periodic_control = model.control_data.create_periodic_control()

        """
        args = {}
        command_name = "PrimeMesh::ControlData/CreatePeriodicControl"
        self._model._print_logs_before_command("create_periodic_control", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("create_periodic_control")
        return result

    def delete_controls(self, control_ids : Iterable[int]) -> DeleteResults:
        """ Deletes the controls of the given ids.


        Parameters
        ----------
        control_ids : Iterable[int]
            Ids of controls to be deleted.

        Returns
        -------
        DeleteResults
            Returns the DeleteResults.

        Examples
        --------
        >>> results = model.control_data.delete_controls([size_control.id, volume_control.id])

        """
        if not isinstance(control_ids, Iterable):
            raise TypeError("Invalid argument type passed for 'control_ids'. Valid argument type is Iterable[int].")
        args = {"control_ids" : control_ids}
        command_name = "PrimeMesh::ControlData/DeleteControls"
        self._model._print_logs_before_command("delete_controls", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("delete_controls", DeleteResults(model = self._model, json_data = result))
        return DeleteResults(model = self._model, json_data = result)

    def get_scope_face_zonelets(self, scope : ScopeDefinition, params : ScopeZoneletParams) -> Iterable[int]:
        """ Gets the face zonelet ids for the given scope.


        Parameters
        ----------
        scope : ScopeDefinition
            Scope definition to evaluate entities.
        params : ScopeZoneletParams
            Parameters to scope zonelets.

        Returns
        -------
        Iterable[int]
            Returns the ids of face zonelets.

        Examples
        --------
        >>> face_zonelets = model.control_data.get_scope_face_zonelets(
        >>>                 prime.ScopeDefinition(model = model,
        >>>                 entity_type = prime.ScopeEntity.FACEZONELETS,
        >>>                 part_expression = "*"),
        >>>                 prime.ScopeZoneletParams(model =model))

        """
        if type(scope).__name__ != 'ScopeDefinition':
            raise TypeError("Invalid argument type passed for 'scope'. Valid argument type is ScopeDefinition.")
        if type(params).__name__ != 'ScopeZoneletParams':
            raise TypeError("Invalid argument type passed for 'params'. Valid argument type is ScopeZoneletParams.")
        args = {"scope" : scope._jsonify(),
        "params" : params._jsonify()}
        command_name = "PrimeMesh::ControlData/GetScopeFaceZonelets"
        self._model._print_logs_before_command("get_scope_face_zonelets", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_scope_face_zonelets")
        return result

    def get_scope_topo_faces(self, scope : ScopeDefinition) -> Iterable[int]:
        """ Gets the topoface ids for the given scope.


        Parameters
        ----------
        scope : ScopeDefinition
            Scope definition to evaluate entities.

        Returns
        -------
        Iterable[int]
            Returns the ids of topofaces.

        Notes
        -----
        **This is a beta API**. **The behavior and implementation may change in future**.

        Examples
        --------
        >>> topo_faces = model.control_data.get_scope_topo_faces(
        >>>                 prime.ScopeDefinition(model = model,
        >>>                 entity_type = prime.ScopeEntity.TOPOFACES,
        >>>                 part_expression = "*"))

        """
        if type(scope).__name__ != 'ScopeDefinition':
            raise TypeError("Invalid argument type passed for 'scope'. Valid argument type is ScopeDefinition.")
        args = {"scope" : scope._jsonify()}
        command_name = "PrimeMesh::ControlData/GetScopeTopoFaces"
        self._model._print_beta_api_warning("get_scope_topo_faces")
        self._model._print_logs_before_command("get_scope_topo_faces", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_scope_topo_faces")
        return result

    def get_scope_parts(self, scope : ScopeDefinition) -> Iterable[int]:
        """ Gets the part ids for the given scope.


        Parameters
        ----------
        scope : ScopeDefinition
            Scope definition to evaluate the part ids.

        Returns
        -------
        Iterable[int]
            Returns the ids of parts.

        Examples
        --------
        >>> part_ids = model.control_data.get_scope_parts(
        >>>                 prime.ScopeDefinition(model = model,
        >>>                 part_expression = "*"))

        """
        if type(scope).__name__ != 'ScopeDefinition':
            raise TypeError("Invalid argument type passed for 'scope'. Valid argument type is ScopeDefinition.")
        args = {"scope" : scope._jsonify()}
        command_name = "PrimeMesh::ControlData/GetScopeParts"
        self._model._print_logs_before_command("get_scope_parts", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_scope_parts")
        return result

    def get_part_zonelets(self, scope : ScopeDefinition) -> List[PartZonelets]:
        """ Creates an array of part zonelet structure using the input ScopeDefinition.


        Parameters
        ----------
        scope : ScopeDefinition
            Input ScopeDefinition.

        Returns
        -------
        List[PartZonelets]
            Returns a list of PartZonelets.


        Examples
        --------
        >>> results = control_data.get_part_zonelets(scope)

        """
        if type(scope).__name__ != 'ScopeDefinition':
            raise TypeError("Invalid argument type passed for 'scope'. Valid argument type is ScopeDefinition.")
        args = {"scope" : scope._jsonify()}
        command_name = "PrimeMesh::ControlData/GetPartZonelets"
        self._model._print_logs_before_command("get_part_zonelets", args)
        result = self._comm.serve(self._model, command_name, self._object_id, args=args)
        self._model._print_logs_after_command("get_part_zonelets", [PartZonelets(model = self._model, json_data = data) for data in result])
        return [PartZonelets(model = self._model, json_data = data) for data in result]

    @property
    def id(self):
        """ Get the id of ControlData."""
        return self._id

    @property
    def name(self):
        """ Get the name of ControlData."""
        return self._name
