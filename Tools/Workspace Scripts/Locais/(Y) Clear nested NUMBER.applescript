-- QLab Scripts 1.9.3 | one dispatch per hotkey and action
set qsLib to load script file ((path to library folder from user domain as text) & "Script Libraries:Qlab:Applescript Utilities.scpt")
set qsEvent to qsLib's beginAction(5, true, false, "Inline: (Y) Clear nested NUMBER")
if qsEvent is missing value then return
set qsDestination to item 3 of qsEvent
set userEnterIntoGroups to true -- Set this to false if you don't want the script to act on children of selected Group Cues

tell application id "com.figure53.QLab.5" to tell qsDestination
	set cuesToProcess to (selected as list)
	set selectedCount to count cuesToProcess
	set currentCueList to current cue list
	set i to 0
	repeat until i = (count cuesToProcess)
		set eachCue to item (i + 1) of cuesToProcess
		if i < selectedCount then -- Don't need to check parentage of cues added to the list as children of selected Group Cues
			if parent of eachCue is not currentCueList then
				set q number of eachCue to ""
			end if
		else
			set q number of eachCue to ""
		end if
		if userEnterIntoGroups is true then
			if q type of eachCue is "Group" then
				set cuesToProcess to cuesToProcess & cues of eachCue
			end if
		end if
		set i to i + 1
	end repeat
end tell