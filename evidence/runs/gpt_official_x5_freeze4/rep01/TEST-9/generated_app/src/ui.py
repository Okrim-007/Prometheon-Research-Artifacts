import sys
import os
from src.persistence import Database
from src.document_manager import DocumentManager
from src.indexer import Indexer
from src.question_processor import QuestionProcessor
from src.answer_generator import AnswerGenerator


def run_ui():
    db = Database('app.db')
    documents_dir = os.path.join(os.path.dirname(__file__), 'documents')
    os.makedirs(documents_dir, exist_ok=True)

    doc_manager = DocumentManager(db, documents_dir)
    indexer = Indexer(db)
    question_processor = QuestionProcessor()
    answer_generator = AnswerGenerator(db)

    print('Scanning and loading documents...')
    doc_manager.scan_and_load_documents()

    print('Indexing documents...')
    documents = doc_manager.get_all_documents()
    for doc in documents:
        indexer.create_or_update_index(doc.id, doc.content)

    print('Ready to accept questions. Type "exit" to quit.')

    while True:
        try:
            question_text = input('Enter your question: ').strip()
            if question_text.lower() == 'exit':
                print('Exiting.')
                break
            question = question_processor.parse(question_text)
            answer = answer_generator.generate_answer(question.text)
            print(f'Answer (confidence {answer.confidence:.2f}):\n{answer.text}\n')
        except Exception as e:
            print(f'Error: {e}')

    db.close()


if __name__ == '__main__':
    run_ui()
