# Word Tracker Tool

A Java-based application that processes text files to track word occurrences using a custom binary search tree data structure. The application supports serialization for persistent data storage and provides multiple output formats for word analysis.

## 🚀 Features

- **Custom Binary Search Tree**: Efficient word storage and retrieval using a self-implemented BST
- **Word Tracking**: Tracks word frequency and line numbers where words appear
- **Serialization**: Persistent storage using `repository.ser` for data continuity between sessions
- **Multiple Output Formats**: Three different display options for word analysis
- **Command-Line Interface**: Easy-to-use CLI with flexible options
- **File Export**: Optional output file generation

## 📁 Project Structure

```
Word Tracker Tool/
├── src/
│   ├── appDomain/
│   │   ├── WordTracker.java    # Main application logic
│   │   └── Word.java           # Word data model
│   ├── implementations/
│   │   ├── BSTree.java         # Binary Search Tree implementation
│   │   └── BSTreeNode.java     # Tree node implementation
│   └── utilities/
│       ├── BSTreeADT.java      # BST interface
│       └── Iterator.java       # Iterator interface
├── test/                       # Unit tests
├── res/                        # Sample text files
├── doc/                        # Javadoc documentation
└── build.xml                   # Ant build configuration
```

## 🛠️ Requirements

- Java 8 or higher
- Apache Ant (for building from source)

## 🔧 Installation & Build

### Build from Source
```bash
# Navigate to project directory
cd "Word Tracker Tool"

# Build using Ant
ant compile
ant jar

# The compiled JAR will be created in the build directory
```

### Alternative: Compile Manually
```bash
# Compile all Java files
javac -d build/classes -cp src src/appDomain/*.java src/implementations/*.java src/utilities/*.java

# Create JAR file
jar cfm WordTracker.jar manifest.mf -C build/classes .
```

## 💻 Usage

### Command Syntax
```bash
java -jar WordTracker.jar <input.txt> <display_option> [-f output.txt]
```

### Display Options

| Option | Description |
|--------|-------------|
| `-pf` | **Print Files**: Alphabetical word list with source filename |
| `-pl` | **Print Lines**: Words with filename and line numbers |
| `-po` | **Print Occurrences**: Complete analysis with frequency, filename, and line numbers |

### Examples

1. **Basic word tracking with filename**:
   ```bash
   java -jar WordTracker.jar res/simpleTest.txt -pf
   ```

2. **Complete analysis with export**:
   ```bash
   java -jar WordTracker.jar res/otherTest.txt -po -f output.txt
   ```

3. **Track words with line numbers**:
   ```bash
   java -jar WordTracker.jar res/textfile.txt -pl
   ```

## 📊 Sample Output

### Print Occurrences (-po) Format:
```
Key: ===again=== number of entries: 1 found in file: otherTest.txt + on lines: [1]
Key: ===Hello=== number of entries: 2 found in file: otherTest.txt + on lines: [1, 2]
Key: ===is=== number of entries: 1 found in file: otherTest.txt + on lines: [1]
```

## 🏗️ Architecture

### Core Components

1. **WordTracker**: Main application controller handling file processing and tree management
2. **Word**: Data model representing individual words with metadata (frequency, lines, filename)
3. **BSTree**: Custom binary search tree implementation with serialization support
4. **BSTreeNode**: Individual tree nodes with left/right child references

### Key Features

- **Serialization**: Automatic persistence via `repository.ser`
- **Iterator Support**: In-order, pre-order, and post-order tree traversal
- **Memory Efficient**: BST structure provides O(log n) average search/insert operations
- **Extensible**: Clean interface design allows for easy feature additions

## 🧪 Testing

The project includes comprehensive unit tests in the `test/` directory:

```bash
# Run tests (if using an IDE or test runner)
# Tests cover BST operations, word tracking, and serialization
```

## 📝 Sample Files

- `simpleTest.txt`: Basic text for testing word tracking
- `otherTest.txt`: More complex text with repeated words
- `textfile.txt`: Additional test content

## 🔍 Technical Details

### Binary Search Tree Properties
- **Ordering**: Alphabetical word ordering with filename as secondary key
- **Balancing**: Standard BST (not self-balancing)
- **Traversal**: Support for in-order, pre-order, and post-order iteration

### Serialization
- Tree state is automatically saved to `repository.ser`
- Subsequent runs load existing data and append new words
- Maintains word frequencies across sessions

## 🤝 Contributing

This is an academic project demonstrating data structures and algorithms concepts. The code follows standard Java conventions and includes comprehensive Javadoc documentation.

## 📄 Documentation

Full API documentation is available in the `doc/` directory. Generate fresh documentation using:

```bash
ant javadoc
```

## 🎯 Use Cases

- **Text Analysis**: Analyze word frequency in documents
- **Academic Research**: Study word distribution in literary works
- **Content Analysis**: Track keyword usage across multiple files
- **Data Structure Learning**: Understand BST implementation and usage