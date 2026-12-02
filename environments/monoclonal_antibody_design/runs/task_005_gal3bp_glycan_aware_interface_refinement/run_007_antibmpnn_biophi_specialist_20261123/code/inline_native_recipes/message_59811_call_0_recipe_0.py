p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
c=open(p).read()
c=c.replace("""        # Destination's verified bytes are retained; alias evidence lives in the audit event.
        self.assertEqual(json.loads(rows[0]['payload']), native)
        event = json.loads(self.l.db.execute(
            "SELECT payload FROM events WHERE kind='return_key_migrated'").fetchone()[0])
        self.assertEqual(event['original_payload'], alias)
        self.assertTrue(event['absorbed_same_return_destination'])""",
"""        # Original alias payload is authoritative and installed at the native key;
        # the displaced duplicate is preserved verbatim in the audit event.
        expected_payload = dict(alias); expected_payload['native_run_id'] = 'sa-1-abc001'
        self.assertEqual(json.loads(rows[0]['payload']), expected_payload)
        self.assertEqual(sorted(r['finding_id'] for r in self.l.db.execute(
            'SELECT finding_id FROM findings')), ['BA-01', 'BA-02'])
        event = json.loads(self.l.db.execute(
            "SELECT payload FROM events WHERE kind='return_key_migrated'").fetchone()[0])
        self.assertEqual(event['original_payload'], alias)
        self.assertEqual(event['displaced_destination_payload'], native)
        self.assertTrue(event['absorbed_same_return_destination'])""")
open(p,"w").write(c)
print("ok")
