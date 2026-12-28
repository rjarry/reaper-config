-- "Save as" adds .RPP to names without an extension. Rename these files to .rpp.

local r = reaper
local names = {} -- last file name of each open project

-- Files which are only opened keep their name, even if it is in upper case.
local function just_written(file)
	local err, _, _, modified = r.JS_File_Stat(file)
	local y, mo, d, h, mi, s = tostring(modified):match("(%d+)%D(%d+)%D(%d+)%D+(%d+)%D(%d+)%D(%d+)")
	if err ~= 0 or not y then
		return false
	end
	local time = os.time({ year = y, month = mo, day = d, hour = h, min = mi, sec = s })
	return math.abs(os.time() - time) < 5
end

-- r.file_exists() also finds song.RPP on network shares that ignore the case.
local function exists(file)
	local dir, name = file:match("^(.*)/([^/]*)$")
	r.EnumerateFiles(dir, -1) -- drop the cached list
	local i, found = 0, r.EnumerateFiles(dir, 0)
	while found and found ~= name do
		i = i + 1
		found = r.EnumerateFiles(dir, i)
	end
	return found ~= nil
end

local function loop()
	r.defer(loop)
	local project, file = r.EnumProjects(-1)
	local key = tostring(project)
	if names[key] == file then
		return
	end
	names[key] = file
	local new = file:gsub("%.RPP$", ".rpp")
	if new == file or not just_written(file) or exists(new) then
		return
	end
	if os.rename(file, new) then
		r.Main_SaveProjectEx(project, new, 8) -- 8: use the new name from now on
	end
end

loop()
