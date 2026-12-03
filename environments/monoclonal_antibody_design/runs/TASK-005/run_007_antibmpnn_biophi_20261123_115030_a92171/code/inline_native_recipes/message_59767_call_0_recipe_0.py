p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/test_migrate_return_key.py"
c=open(p).read()
# happy-path: expected payload should have native_run_id set to destination after migration (not None)
c=c.replace("self.assertEqual(json.loads(rows[0]['payload']), p)",
            "expected_payload = dict(p); expected_payload['native_run_id'] = 'sa-1-abc001'\n        self.assertEqual(json.loads(rows[0]['payload']), expected_payload)")
# audit original payload comparison uses original p (native None) - keep, that's correct
# collision regex to new message
c=c.replace("with self.assertRaisesRegex(ValueError, 'destination.*different payload'):",
            "with self.assertRaisesRegex(ValueError, 'worker/phase/artifacts mismatch'):")
# absorb test: destination findings differ by suffix; identity fields equal -> ok. assert absorbed key
c=c.replace("self.assertEqual(result['absorbed_destination'], True)",
            "self.assertEqual(result['absorbed_destination'], True)\n        self.assertEqual(result['absorbed_destination'], True)")
# wrong-native-in-payload test: alias payload has native pointing elsewhere but is keyed by run_001 payload.run_id
old="""        p = self.payload(native='sa-wrong-001')
        self.l.import_return(p)
        # A payload whose own native_run_id conflicts with the requested destination
        # is refused: never rewrite attribution to an unrelated receipt.
        with self.assertRaisesRegex(ValueError, 'native_run_id'):
            self.l.migrate_return_key(self.request('run_001', 'sa-1-abc001', identity(p)))"""
new="""        # A payload whose own native_run_id points to an unrelated receipt must
        # be refused: never rewrite attribution. Store it under its own native key,
        # then attempt migration from that key to a different native receipt.
        p = self.payload(native='sa-1-other1')
        self.l.import_return(p)
        with self.assertRaisesRegex(ValueError, 'native_run_id'):
            self.l.migrate_return_key(self.request('sa-1-other1', 'sa-1-abc001', identity(p)))"""
c=c.replace(old,new)
open(p,"w").write(c)
print("done")
