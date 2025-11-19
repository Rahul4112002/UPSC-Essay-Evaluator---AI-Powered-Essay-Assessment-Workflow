from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from typing import TypedDict, Annotated
from pydantic import BaseModel, Field
import operator
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq model
model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0.7
)

# Define structured output schema using Pydantic
class EvaluationSchema(BaseModel):
    feedback: str = Field(description='Detailed feedback for the essay')
    score: int = Field(description='Score out of 10', ge=0, le=10)
    
# Create structured model with structured output
structured_model = model.with_structured_output(
    EvaluationSchema
)

# State with annotated list aggregation
class UPSCState(TypedDict):
    essay: str
    language_feedback: str
    analysis_feedback: str
    clarity_feedback: str
    overall_feedback: str
    individual_scores: Annotated[list[int], operator.add]  # Automatic list merging!
    avg_score: float
    
# Parallel evaluation nodes
def evaluate_language(state: UPSCState):
    prompt = f'''Evaluate the language quality of the following essay and provide feedback and assign a score out of 10:
{state["essay"]}'''
    output = structured_model.invoke(prompt)
    return {
        'language_feedback': output.feedback, 
        'individual_scores': [output.score]
    }
    
def evaluate_analysis(state: UPSCState):
    prompt = f'''Evaluate the depth of analysis of the following essay and provide feedback and assign a score out of 10:
{state["essay"]}'''
    output = structured_model.invoke(prompt)
    return {
        'analysis_feedback': output.feedback, 
        'individual_scores': [output.score]
    }
    
def evaluate_thought(state: UPSCState):
    prompt = f'''Evaluate the clarity of thought of the following essay and provide feedback and assign a score out of 10:
{state["essay"]}'''
    output = structured_model.invoke(prompt)
    return {
        'clarity_feedback': output.feedback, 
        'individual_scores': [output.score]
    }
    

def final_evaluation(state: UPSCState):
    # Generate summary feedback
    prompt = f'''Based on the following feedbacks, create a comprehensive summarized feedback:

Language Feedback: {state["language_feedback"]}

Depth of Analysis Feedback: {state["analysis_feedback"]}

Clarity of Thought Feedback: {state["clarity_feedback"]}'''
    
    overall_feedback = model.invoke(prompt).content
    
    # Calculate average score
    avg_score = sum(state['individual_scores']) / len(state['individual_scores'])
    
    return {
        'overall_feedback': overall_feedback, 
        'avg_score': round(avg_score, 2)
    }
    
# Build the graph
graph = StateGraph(UPSCState)

# Add nodes
graph.add_node('evaluate_language', evaluate_language)
graph.add_node('evaluate_analysis', evaluate_analysis)
graph.add_node('evaluate_thought', evaluate_thought)
graph.add_node('final_evaluation', final_evaluation)

# Create parallel edges (fan-out pattern)
graph.add_edge(START, 'evaluate_language')
graph.add_edge(START, 'evaluate_analysis')
graph.add_edge(START, 'evaluate_thought')

# Converge to final evaluation (fan-in pattern)
graph.add_edge('evaluate_language', 'final_evaluation')
graph.add_edge('evaluate_analysis', 'final_evaluation')
graph.add_edge('evaluate_thought', 'final_evaluation')

graph.add_edge('final_evaluation', END)

# Compile workflow
workflow = graph.compile()

# Execute with sample essay
if __name__ == "__main__":

    
    initial_state = {
        'essay': """Technology has revolutionized education by making learning more accessible and interactive. 
        Online platforms enable students from remote areas to access quality education. However, excessive screen 
        time and digital distractions pose challenges. A balanced approach combining traditional and modern methods 
        ensures holistic development of students."""
    }
    
    result = workflow.invoke(initial_state)
    
    print("=" * 50)
    print("UPSC ESSAY EVALUATION RESULTS")
    print("=" * 50)
    print(f"\n📝 Language Quality Score: {result['individual_scores'][0]}/10")
    print(f"Feedback: {result['language_feedback']}\n")
    
    print(f"🔍 Analysis Depth Score: {result['individual_scores'][1]}/10")
    print(f"Feedback: {result['analysis_feedback']}\n")
    
    print(f"💭 Clarity of Thought Score: {result['individual_scores'][2]}/10")
    print(f"Feedback: {result['clarity_feedback']}\n")
    
    print("=" * 50)
    print(f"⭐ OVERALL AVERAGE SCORE: {result['avg_score']}/10")
    print("=" * 50)
    print(f"\n📊 Final Evaluation:\n{result['overall_feedback']}")