p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
c=open(p).read()
c=c.replace("""        self.assertEqual([r['run_id'] for r in rows], ['sa-1-abc001'])
        self.assertEqual(json.loads(rows[0]['payload']), alias)

    # --- mismatch / validation guards ---""",
"""        self.assertEqual([r['run_id'] for r in rows], ['sa-1-abc001'])
        # Destination's verified bytes are retained; alias evidence lives in the audit event.
        self.assertEqual(json.loads(rows[0]['payload']), native)
        event = json.loads(self.l.db.execute(
            "SELECT payload FROM events WHERE kind='return_key_migrated'").fetchone()[0])
        self.assertEqual(event['original_payload'], alias)
        self.assertTrue(event['absorbed_same_return_destination'])

    # --- mismatch / validation guards ---""")
open(p,"w").write(c)
print("ok")
