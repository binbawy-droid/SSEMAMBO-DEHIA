# BINBAWY TECH UG - secure OpenCode launcher
# Prompts for a short-lived Supabase access token and keeps it in process memory only.
$ErrorActionPreference = "Stop"

$workspace = "C:\Users\jAST\Desktop\BINBAWY TECH UG Command Centre"
$supabaseUrl = "https://sfcricqrwzqzcegfktmc.supabase.co"
# Publishable key: public client key already used by the owner dashboard; RLS remains authoritative.
$publishableKey = "sb_publishable_xidfw3k2Uo2JiiRwJGAHBw_M_fsGPxt"

if (-not (Test-Path -LiteralPath $workspace)) {
    throw "BINBAWY OpenCode workspace was not found: $workspace"
}
if (-not (Get-Command opencode -ErrorAction SilentlyContinue)) {
    throw "OpenCode CLI is not available in PATH. Install or repair OpenCode, then retry."
}

$secureToken = Read-Host "Paste the temporary Supabase access token copied from the owner dashboard" -AsSecureString
if ($secureToken.Length -lt 80) {
    $secureToken.Dispose()
    throw "The access token looks incomplete. Copy a fresh token from the signed-in owner dashboard."
}

$tokenPointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureToken)
try {
    $plainToken = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($tokenPointer)
}
finally {
    [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($tokenPointer)
    $secureToken.Dispose()
}

$env:BINBAWY_SUPABASE_URL = $supabaseUrl
$env:BINBAWY_SUPABASE_PUBLISHABLE_KEY = $publishableKey
$env:BINBAWY_SUPABASE_ACCESS_TOKEN = $plainToken
$env:BINBAWY_COMMAND_CENTRE_URL = "https://binbawy-tech-ug.vercel.app"

try {
    Set-Location -LiteralPath $workspace
    Write-Host "Starting OpenCode with the BINBAWY Supabase bridge. The session token is process-scoped and will not be written to disk."
    & opencode
}
finally {
    Remove-Item Env:BINBAWY_SUPABASE_ACCESS_TOKEN -ErrorAction SilentlyContinue
    Remove-Item Env:BINBAWY_SUPABASE_PUBLISHABLE_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:BINBAWY_SUPABASE_URL -ErrorAction SilentlyContinue
    Remove-Item Env:BINBAWY_COMMAND_CENTRE_URL -ErrorAction SilentlyContinue
    $plainToken = $null
}
