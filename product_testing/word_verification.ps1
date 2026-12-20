# Run in Windows PowerShell with desktop Word and US English proofing installed.
# From the project root: .\product_testing\word_verification.ps1
# To save a separate run, pipe the output to Out-File with a new filename.
$ErrorActionPreference = 'Stop'
$cases = @(
    @('H7','Mujhe yeh reprot kal tak chahiye.','reprot','report'),
    @('H8','Aaj ka schedual bahut busy hai.','schedual','schedule'),
    @('H11','Client ne feedbak diya hai, uspe kaam karna hai.','feedbak','feedback'),
    @('H12','Kal ka meeting cancel ho gaya, plese inform karo.','plese','please')
)
$word = New-Object -ComObject Word.Application
if ($word.Visible -or $word.Documents.Count) { throw 'A separate Word instance is needed.' }
$doc = $null
try {
    $doc = $word.Documents.Add()
    "Run time: $(Get-Date -Format o)"
    "Word for Windows $($word.Version), build $($word.Build)"
    'Range.GetSpellingSuggestions() | English (United States) | LCID 1033'
    'Case | Input | Expected | First suggestion | Result'
    $passed = 0
    foreach ($case in $cases) {
        $id, $sentence, $typo, $expected = $case
        $doc.Content.Text = $sentence
        $doc.Content.LanguageID = 1033
        $start = $sentence.IndexOf($typo)
        $range = $doc.Range($start, ($start + $typo.Length))
        $range.LanguageID = 1033
        if ($range.Text -cne $typo -or $range.LanguageID -ne 1033) { throw "Invalid range for $id" }
        $choices = $range.GetSpellingSuggestions()
        $first = if ($choices.Count) { $choices.Item(1).Name } else { '(none)' }
        $result = 'FAIL'
        if ($first -ceq $expected) { $passed++; $result = 'PASS' }
        "$id | $typo | $expected | $first | $result"
    }
    "Correct first suggestions: $passed/$($cases.Count)"
} finally {
    if ($doc) { $doc.Close(0) }
    $word.Quit(0)
}
