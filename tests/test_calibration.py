import statistics
import unittest

from science_envs.calibration import CalibrationEnv, TOLERANCE, make_task, reference_solution, verify
from science_envs.contracts import ValidationError, canonical_sha256


class CalibrationTests(unittest.TestCase):
    def test_determinism_and_split_independence(self):
        train, observation = make_task(42)
        test, other = make_task(42, "test")
        self.assertEqual((train, observation), make_task(42))
        self.assertEqual(observation, other)
        self.assertEqual(train.input_sha256, test.input_sha256)
        self.assertEqual(train.source_group_id, test.source_group_id)
        self.assertEqual(train.input_sha256, canonical_sha256(observation))
        self.assertNotEqual(observation, make_task(43)[1])

    def test_matches_independent_standard_library_solver(self):
        for seed in (0, 1, 42, 2 ** 63 - 1):
            with self.subTest(seed=seed):
                _, observation = make_task(seed)
                data = observation["data"]
                independent = statistics.linear_regression(data["x"], data["y"])
                expected = reference_solution(observation)
                self.assertAlmostEqual(independent.slope, expected["slope"], places=12)
                self.assertAlmostEqual(independent.intercept, expected["intercept"], places=12)
                verdict = verify(observation, {"slope": independent.slope, "intercept": independent.intercept})
                self.assertTrue(verdict.success)
                self.assertEqual(1, verdict.reward)
                self.assertEqual({"slope_abs_error", "intercept_abs_error"}, set(verdict.metrics))

    def test_known_linear_data_accepts_integer_coefficients(self):
        _, observation = make_task(0)
        observation["data"]["y"] = [2 * x + 1 for x in observation["data"]["x"]]
        self.assertEqual({"slope": 2.0, "intercept": 1.0}, reference_solution(observation))
        self.assertTrue(verify(observation, {"slope": 2, "intercept": 1}).success)

    def test_tolerance_and_wrong_answer(self):
        _, observation = make_task(7)
        correct = reference_solution(observation)
        near = {**correct, "slope": correct["slope"] + TOLERANCE / 2}
        wrong = {**correct, "slope": correct["slope"] + TOLERANCE * 2}
        self.assertTrue(verify(observation, near).success)
        result = verify(observation, wrong)
        self.assertEqual("completed", result.status)
        self.assertEqual(0, result.reward)
        self.assertFalse(result.success)

    def test_malformed_answer_and_extreme_numbers(self):
        _, observation = make_task(1)
        invalid = [None, [], {}, {"slope": 1}, {"slope": 1, "intercept": 0, "extra": 1}]
        invalid += [{"slope": x, "intercept": 0} for x in (
            True, False, "1", None, float("nan"), float("inf"), 10 ** 1000,
        )]
        for answer in invalid:
            with self.subTest(answer=answer):
                result = verify(observation, answer)
                self.assertEqual("invalid_submission", result.status)
                self.assertEqual(0, result.reward)
        result = verify(observation, {"slope": 1e308, "intercept": -1e308})
        self.assertEqual("completed", result.status)
        self.assertFalse(result.success)

    def test_malformed_reference_is_infrastructure_error(self):
        _, observation = make_task(2)
        invalid = [None, {}, {**observation, "coefficient_tolerance": True}]
        for data in ({"x": [0] * 7, "y": [1] * 7},
                     {"x": list(range(-3, 4)), "y": [float("nan")] * 7},
                     {"x": list(range(-3, 4)), "y": [1e308] * 7},
                     {"x": list(range(-3, 4)), "y": [1]},
                     {"x": list(range(-3, 4)), "y": [True] * 7}):
            invalid.append({**observation, "data": data})
        for reference in invalid:
            with self.subTest(reference=reference):
                result = verify(reference, {"slope": 0, "intercept": 0})
                self.assertEqual("error", result.status)
                self.assertIsNone(result.reward)

    def test_invalid_seed_or_split(self):
        for seed in (-1, 2 ** 63, True, False, 1.0, "1", None):
            with self.subTest(seed=seed), self.assertRaises(ValidationError):
                make_task(seed)
        with self.assertRaises(ValidationError):
            make_task(0, "validation")

    def test_lifecycle_and_observation_isolation(self):
        environment = CalibrationEnv()
        with self.assertRaises(RuntimeError):
            environment.step({})
        with self.assertRaises(RuntimeError):
            _ = environment.manifest
        observation = environment.reset(seed=10)
        answer = reference_solution(observation)
        observation["data"]["y"][0] = 999
        self.assertTrue(environment.step(answer).success)
        with self.assertRaises(RuntimeError):
            environment.step(answer)
        environment.reset(seed=10)
        self.assertEqual("invalid_submission", environment.step({}).status)
        with self.assertRaises(RuntimeError):
            environment.step(answer)


if __name__ == "__main__":
    unittest.main()
