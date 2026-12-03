# plan is frozen in DB; we only edit future stage commands via new stage replacements is heavy.
# Simpler: P4 command in DB still points to diffab python. The stage hasn't run yet. We run the script manually with struct-filter python,
# then need evidence validated against the DB stage whose command was diffab python... validate() doesn't recheck command, only state=validating.
# State transitions: schedule -> launching/running via DB. To keep receipts honest, patch DB command? No — sanctioned path: replace-stage before execution.
print('note: use replace-stage for P4 with corrected interpreter')
