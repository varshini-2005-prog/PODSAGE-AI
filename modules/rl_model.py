"""
🤖 REINFORCEMENT LEARNING MODULE - Q-LEARNING FOR SUMMARIZATION
Uses Q-learning to intelligently select important sentences from text
"""

import numpy as np
import random
from nltk.tokenize import sent_tokenize
import nltk
import re

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')


class RLAgent:
    """
    Q-Learning Agent for Sentence Selection
    
    States: Sentence indices in the text
    Actions: SELECT (include in summary) or SKIP (exclude from summary)
    Goal: Build a summary by selecting important sentences
    """
    
    def __init__(self, num_sentences, learning_rate=0.1, discount_factor=0.9, epsilon=0.3):
        """
        Initialize the RL Agent
        
        Args:
            num_sentences (int): Total number of sentences in the text
            learning_rate (float): How fast the agent learns
            discount_factor (float): Importance of future rewards
            epsilon (float): Probability of random action (exploration)
        """
        self.num_sentences = num_sentences
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.epsilon = epsilon
        
        # Q-table: rows=sentence index, cols=actions (0=SKIP, 1=SELECT)
        self.q_table = np.zeros((num_sentences, 2))
        
        # Track selected sentences
        self.selected_indices = []
        self.keyword_counts = {}
        self.max_keyword_count = 1
    
    def extract_keywords(self, sentences, top_n=5):
        """Extract simple keywords from all sentences using word frequency."""
        text = " ".join(sentences).lower()
        words = re.findall(r"[a-zA-Z0-9']+", text)
        stopwords = {
            'the', 'and', 'is', 'to', 'of', 'in', 'a', 'an', 'for', 'on', 'with',
            'that', 'this', 'it', 'as', 'are', 'was', 'by', 'from', 'at', 'be',
            'or', 'but', 'not', 'have', 'has', 'had', 'which', 'their', 'its'
        }
        freq = {}
        for word in words:
            if word in stopwords:
                continue
            freq[word] = freq.get(word, 0) + 1
        top = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:top_n]
        self.keyword_counts = {word: count for word, count in top}
        self.max_keyword_count = max(self.keyword_counts.values(), default=1)

    def get_action(self, state):
        """
        Choose action using epsilon-greedy strategy
        - Explore: Random action with probability epsilon
        - Exploit: Best known action with probability 1-epsilon
        
        Args:
            state (int): Current sentence index
            
        Returns:
            int: Action (0=SKIP, 1=SELECT)
        """
        
        # Explore (random action) or Exploit (best action)
        if random.random() < self.epsilon:
            # Random exploration
            return random.choice([0, 1])
        else:
            # Choose action with highest Q-value
            if self.q_table[state, 1] > self.q_table[state, 0]:
                return 1  # SELECT
            else:
                return 0  # SKIP
    
    
    def calculate_reward(self, sentence, action, index, num_sentences):
        """
        Calculate reward for selecting/skipping a sentence.
        
        Reward logic:
        - SELECT action: reward keywords, length, and early position.
        - SKIP action: small reward to avoid over-selection.
        """
        sentence_words = re.findall(r"[a-zA-Z0-9']+", sentence.lower())
        sentence_length = len(sentence_words)

        # Keyword importance: more frequent keywords are more valuable
        keyword_score = 0.0
        for word in sentence_words:
            keyword_score += self.keyword_counts.get(word, 0)
        if self.max_keyword_count > 0:
            keyword_score = min(keyword_score / self.max_keyword_count, 2.0)

        # Sentence length reward: prefer moderately long sentences
        length_score = min(sentence_length / 18, 1.0)
        if sentence_length < 5:
            length_score *= 0.5

        # Position reward: earlier sentences are slightly more important
        position_score = 1.0 - (index / max(num_sentences - 1, 1))
        position_score = max(position_score, 0.1)

        if action == 1:  # SELECT
            reward = 0.4 * keyword_score + 0.4 * length_score + 0.2 * position_score
            # Penalize extremely short sentences
            if sentence_length < 5:
                reward -= 0.2
            reward = max(reward, 0.05)
        else:  # SKIP
            reward = 0.05

        return reward
    
    
    def train(self, sentences, episodes=10):
        """
        Train the RL agent on given sentences
        
        Args:
            sentences (list): List of sentences to train on
            episodes (int): Number of training episodes
        """
        
        num_sentences = len(sentences)
        self.extract_keywords(sentences)
        
        for episode in range(episodes):
            self.selected_indices = []
            total_reward = 0
            
            # Go through each sentence
            for t in range(num_sentences):
                # Get action using epsilon-greedy
                action = self.get_action(t)
                
                # Calculate reward
                reward = self.calculate_reward(sentences[t], action, t, num_sentences)
                total_reward += reward
                
                # If selecting sentence, add to summary
                if action == 1:
                    self.selected_indices.append(t)
                
                # Q-learning update formula
                # Q(s,a) = Q(s,a) + α[r + γ*maxQ(s',a') - Q(s,a)]
                
                # Get next state max Q value
                if t + 1 < num_sentences:
                    next_max_q = np.max(self.q_table[t + 1, :])
                else:
                    next_max_q = 0
                
                # Update Q-table
                old_q = self.q_table[t, action]
                new_q = old_q + self.learning_rate * (reward + self.discount_factor * next_max_q - old_q)
                self.q_table[t, action] = new_q
            
            # Decay epsilon: explore less over time
            self.epsilon *= 0.95
        
        print(f"RL Agent trained on {num_sentences} sentences")
    
    
    def summarize(self, sentences, compression_ratio=0.4):
        """
        Generate summary using trained Q-table
        
        Args:
            sentences (list): List of sentences
            compression_ratio (float): Desired summary length ratio (0.4 = 40% of original)
            
        Returns:
            str: Generated summary
        """
        
        num_sentences = len(sentences)
        target_count = max(1, int(num_sentences * compression_ratio))
        if num_sentences > 1:
            target_count = max(2, target_count)
        
        # Score each sentence based on Q-values and position boost
        scores = []
        for i in range(num_sentences):
            score = self.q_table[i, 1]
            position_bonus = 0.1 * (1.0 - (i / max(num_sentences - 1, 1)))
            scores.append((i, score + position_bonus))
        
        # Sort by score and take top sentences
        scores.sort(key=lambda x: x[1], reverse=True)
        selected = sorted([idx for idx, score in scores[:target_count]])
        
        # Build summary maintaining original order
        summary_sentences = [sentences[i] for i in selected]
        summary = " ".join(summary_sentences)
        
        return summary, selected


def rl_summarize(text, compression_ratio=0.4):
    """
    Summarize text using Reinforcement Learning
    
    Args:
        text (str): Input text to summarize
        compression_ratio (float): Desired summary length (0.4 = 40%)
        
    Returns:
        dict: Contains summary, selected indices, and Q-values
    """
    
    # Split text into sentences
    sentences = sent_tokenize(text)
    
    if len(sentences) == 0:
        return {
            "summary": "",
            "selected_indices": [],
            "total_sentences": 0,
            "summary_sentences": 0
        }
    
    # Create and train agent
    agent = RLAgent(len(sentences), epsilon=0.4)
    agent.train(sentences, episodes=15)
    
    # Generate summary
    summary, selected_indices = agent.summarize(sentences, compression_ratio)
    
    return {
        "summary": summary,
        "selected_indices": selected_indices,
        "total_sentences": len(sentences),
        "summary_sentences": len(selected_indices),
        "original_sentences": sentences
    }


if __name__ == "__main__":
    # Test the module
    sample_text = """
    Artificial intelligence is transforming industries worldwide. 
    Machine learning enables computers to learn from data. 
    Deep learning uses neural networks for complex tasks. 
    Natural language processing helps computers understand human language. 
    Computer vision allows machines to interpret images.
    """
    
    result = rl_summarize(sample_text, compression_ratio=0.4)
    print("📄 Original:", result["total_sentences"], "sentences")
    print("✨ Summary:", result["summary_sentences"], "sentences")
    print("📝 Summary:", result["summary"])
