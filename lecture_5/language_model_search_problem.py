import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForCausalLM

from lecture_5.search_problem import SearchProblem
from lecture_5.step import Step

class LanguageModelSearchProblem(SearchProblem):
    def __init__(self, prompt: str, model_id: str = "Qwen/Qwen3-0.6B"):
        self.prompt = prompt
        self.model_id = model_id
        # Tokenizer converts string to list of integers (and back)
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_id)
        # Load the model
        self.model = AutoModelForCausalLM.from_pretrained(self.model_id, dtype=torch.float16).eval()

    def start_state(self) -> str:
        """State starts with prompt."""
        return self.prompt  # @inspect self.prompt
    
    def successors(self, state: str) -> list[Step]:  # @inspect state
        """Return successors from `state`."""
        # Tokenize the state (prompt + prefix of the response so far)
        input_ids = self.tokenizer(state, return_tensors="pt")["input_ids"]  # @inspect input_ids

        # Get probabilities over next token
        all_logits = self.model(input_ids=input_ids).logits  # Logits for all tokens @inspect all_logits.shape
        next_token_logits = all_logits[0, -1, :]  # Get the logits for the last token
        next_token_probs = F.softmax(next_token_logits, dim=-1)  # Convert to probabilities
        topk = torch.topk(input=next_token_probs, k=5)  # Keep only the top 5 tokens @inspect topk

        # Build a successor for each of the top 5 tokens
        successors = []
        for index, prob in zip(topk.indices, topk.values):  # @inspect prob
            action = index.item()  # @inspect action

            # Maximize product of probabilities = minimize sum of log probabiltiies (costs)
            cost = -torch.log(prob).item()  # @inspect prob cost

            # Here's where we end up
            new_state = state + self.tokenizer.decode([action])  # @inspect new_state

            # If the resulting state is the end and has a number, get a big reward (negative cost)
            if self.is_complete_sentence(new_state) and self.contains_number(new_state):
                cost -= 100  # @inspect cost

            successors.append(Step(action=action, cost=cost, state=new_state))  # @inspect successors

        return successors

    def is_end(self, state: str) -> bool:
        """We're done once we get well-formed JSON."""
        return self.is_complete_sentence(state)

    @staticmethod
    def is_complete_sentence(state: str) -> bool:
        return state.endswith(")")

    @staticmethod
    def contains_number(state: str) -> bool:
        try:
            eval(state)  # Dangerous!!!
            return True
        except:
            return False
