# Can we migrate a fresh-delivered payload (native_run_id = fresh id) keyed at a temp alias,
# to destination = the fresh id? Guard: original.native in (None, native) -> fresh == native -> OK.
# dest (fresh row) identity must match alias identity -> yes (same payload).
# The result: alias row deleted, dest row kept/updated. But stale row is untouched.
# So closure still sees stale row. CONFIRMED no supported path to retire a self-keyed stale row.
print('Confirmed by code reading:')
print(' - migrate deletes ALIAS, keeps DEST')
print(' - to retire stale row it must be the alias; but its payload.native == stale id == its key')
print(' - migrate to fresh id requires payload.native in (None, fresh); stale payload.native == stale != fresh -> refused')
print(' - import_return refuses replacing frozen stale row')
print(' -> no supported API path to remove self-keyed stale rows without runtime change')
