<script>
  export let comments = [];
  export let postId;

  const handleUpVote = async (id, commentpostId) => {
    console.log("client commentpostId: ", commentpostId)
    await fetch(`http://localhost:5001/vote`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        voteType: 'upvote',
        data:{
          id: id,
          postId: commentpostId
        }})
    });
  }

  const handleDownVote = async (id, commentpostId) => {
    console.log("client commentpostId: ", commentpostId)
    await fetch(`http://localhost:5001/vote`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        voteType: 'downvote',
        data:{
          id: id,
          postId: commentpostId
        }})
    });
  }

</script>

<ul>
  {#each comments as comment (comment.id)}
    <li>{comment.content} {comment.status} {comment.vote}</li>
    <button on:click={handleUpVote(comment.id, comment.postId)}>upvote</button> 
    <button on:click={handleDownVote(comment.id, comment.postId)}>downvote</button>
  {/each}
</ul>
