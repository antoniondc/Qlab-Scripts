--------------------------------------------------------------------------------
-- Inicializa as Utilities
--------------------------------------------------------------------------------
property QS_TARGET_ID : "" -- Optional workspace UUID
global EDIT_ONLY
--set EDIT_ONLY to true -- Run only in Edit mode

set utils to getScriptFromLibrary("Applescript Utilities.scpt")
utils's initGlobals()
set qsAction to getScriptFromLibrary("Workspace Import.scpt")
set qsKey to utils's bindWorkspace(qsMajor of qsAction, QS_TARGET_ID, qsPicker of qsAction)
if qsKey is missing value then return
set qsExpectedID of qsAction to qsKey
run qsAction

on getScriptFromLibrary(relativeSubPath)
	return load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:" & relativeSubPath)
end getScriptFromLibrary

--------------------------------------------------------------------------------
-- Script metadata
--------------------------------------------------------------------------------
property SCRIPT_ID : "qlab.recall.import-scripts-as-cues-or-linked"
property SCRIPT_VERSION : "3.8"
property SCRIPT_DESCRIPTION : "Imports scripts into QLab as embedded or linked Script cues."
property SEPARATE_PROCESS : false
property SCRIPT_AUTHOR : "Antonio Nunes"
property URL : "https://github.com/antoniondc/Qlab-Scripts"
property QLAB_COMPATIBILITY : "4.7+"
property REQUIRES_PERMISSIONS : "Automation (QLab), Automation (System Events)"
property DEPENDENCIES : "Workspace Import.scpt"
