$folders = @(
"01-Command-Line",
"02-Python-Installation",
"03-First-Program",
"04-Data-Types",
"05-Numbers",
"06-Variables",
"07-Strings",
"08-String-Methods",
"09-String-Formatting",
"10-Lists",
"11-Dictionaries",
"12-Tuples",
"13-Sets",
"14-Booleans",
"15-File-IO"
)

foreach ($folder in $folders) {
    if (Test-Path $folder) {
        Remove-Item $folder -Recurse -Force
    }
}